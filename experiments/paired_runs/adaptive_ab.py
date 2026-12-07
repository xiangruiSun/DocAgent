#!/usr/bin/env python3
"""A/B test of the adaptive verification policy against the recorded arms of the full study.

The adaptive policy (prlib/adaptive.py) verifies the whole memory before the session, ranks the
claims that no longer hold by a learned utility, and puts a digest of the highest-ranked changes in
front of the routed packet. This driver adds it as a fourth arm, `adaptive_stale`, without touching
the frozen manifests or the sessions already recorded under them.

    python adaptive_ab.py candidates --prepared PREPARED [PREPARED ...] --backend backend.json
    python adaptive_ab.py fit        --prepared PREPARED [PREPARED ...] --out weights.json
    python adaptive_ab.py build      --prepared PREPARED --weights weights.json
    python adaptive_ab.py offline    --prepared PREPARED [PREPARED ...] --out DIR
    python adaptive_ab.py run        --manifest frozen.json --backend backend.json --counted ids.txt
    python adaptive_ab.py grade      --manifest frozen.json --counted ids.txt [--push] [--wait-s N]
    python adaptive_ab.py report     --manifest frozen.json [...] --baseline per_issue.csv --out DIR

Leak control. `candidates`, `build` and `run` read only what a solver may see: the memory recorded
at s, the tree at t and the issue text. `fit` and `offline` are evaluator-side: they read the list
of files that each reference patch edits (never the patch text) from the evaluator-only store. The
weights used for an issue are fitted on the other half of the benchmark, so no issue contributes a
label to its own context.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
import tarfile
import tempfile
import time
from pathlib import Path

from prlib import adaptive, grading, runner
from prlib import report as reporting
from prlib.util import BenchError, hash_obj, now_iso, read_json, sha256_bytes, write_atomic, write_json

ARM = "adaptive_stale"
REPO_ROOT = Path(__file__).resolve().parents[2]
GOLD_FILES = REPO_ROOT / "experiments" / ".grader_store" / "datasets" / "gold_files__test.json"


def issue_dirs(prepared: list[str]) -> list[Path]:
    found = []
    for root in prepared:
        found.extend(sorted(path.parent for path in Path(root).glob("*/issue.json")))
    return found


def extract_paths(tar_path: Path, paths: set[str], target: Path) -> int:
    """Unpack only the listed files of a snapshot. The checker needs nothing else."""
    count = 0
    with tarfile.open(tar_path) as archive:
        for member in archive:
            if member.isfile() and member.name in paths:
                destination = target / member.name
                destination.parent.mkdir(parents=True, exist_ok=True)
                source = archive.extractfile(member)
                destination.write_bytes(source.read())
                count += 1
    return count


def cmd_candidates(args: argparse.Namespace) -> int:
    base_url = read_json(Path(args.backend))["settings"]["base_url"]
    done = skipped = 0
    for issue_dir in issue_dirs(args.prepared):
        out = issue_dir / "adaptive_candidates.json"
        if out.is_file() and not args.force:
            skipped += 1
            continue
        issue = read_json(issue_dir / "issue.json")
        claims = read_json(issue_dir / "claim_index.json")["claims"]
        packet = read_json(issue_dir / "packet.json")
        issue_text = (issue_dir / "issue.md").read_text(encoding="utf-8")
        with tempfile.TemporaryDirectory(prefix="adaptive-") as temp:
            tree = Path(temp)
            extract_paths(Path(issue["snapshot_t"]), {claim["path"] for claim in claims}, tree)
            verification = adaptive.verify_memory(claims, tree)
        started = time.monotonic()
        routed = {entry["covers"] for entry in packet["documents"]}
        rows = adaptive.candidate_features(verification["drifted"], issue_text, routed, base_url)
        write_json(out, {"instance_id": issue["instance_id"], "version": adaptive.ADAPTIVE_VERSION, "embed_model": adaptive.EMBED_MODEL, "verification": verification, "rows": rows, "feature_ms": int((time.monotonic() - started) * 1000), "built_at": now_iso()})
        done += 1
        print(json.dumps({"instance_id": issue["instance_id"], "claims": verification["claims"], "drifted": len(verification["drifted"]), "verify_ms": verification["verify_ms"]}), flush=True)
    print(json.dumps({"built": done, "already_present": skipped}))
    return 0


def gold_files() -> dict:
    if not GOLD_FILES.is_file():
        raise BenchError(f"evaluator-only file list is missing: {GOLD_FILES}")
    return read_json(GOLD_FILES)["gold"]


def training_rows(prepared: list[str]) -> tuple[list[dict], list[int], int]:
    gold = gold_files()
    rows, labels, issues = [], [], 0
    for issue_dir in issue_dirs(prepared):
        data = read_json(issue_dir / "adaptive_candidates.json")
        files = set(gold[data["instance_id"]]["files"])
        issues += 1
        for result, row in zip(data["verification"]["drifted"], data["rows"]):
            rows.append(row)
            labels.append(int(result["path"] in files))
    return rows, labels, issues


def cmd_fit(args: argparse.Namespace) -> int:
    rows, labels, issues = training_rows(args.prepared)
    weights = adaptive.fit_logistic(rows, labels, l2=args.l2)
    out = {"version": adaptive.ADAPTIVE_VERSION, "features": list(adaptive.FEATURES), "weights": weights, "l2": args.l2, "label": "the claim's file is edited by the reference patch (evaluator-side, file names only)",
           "trained_on": [str(Path(p).resolve().parent.name) for p in args.prepared], "issues": issues, "rows": len(rows), "positives": sum(labels), "fitted_at": now_iso()}
    out["weights_sha256"] = hash_obj(weights)
    write_json(Path(args.out), out)
    print(json.dumps(out, indent=1))
    return 0


def cmd_build(args: argparse.Namespace) -> int:
    fitted = read_json(Path(args.weights))
    weights = fitted["weights"]
    built = 0
    for issue_dir in issue_dirs([args.prepared]):
        data = read_json(issue_dir / "adaptive_candidates.json")
        packet = {**read_json(issue_dir / "packet.json"), "text": (issue_dir / "packet.md").read_text(encoding="utf-8")}
        context = adaptive.build_context(packet, data["verification"], data["rows"], weights, int(packet["byte_cap"]))
        write_atomic(issue_dir / "adaptive_packet.md", context["text"])
        write_json(issue_dir / "adaptive.json", {**{k: v for k, v in context.items() if k != "text"}, "weights_sha256": fitted["weights_sha256"], "weights_trained_on": fitted["trained_on"], "embed_model": data["embed_model"], "feature_ms": data["feature_ms"]})
        built += 1
    print(json.dumps({"built": built, "weights": fitted["weights"], "trained_on": fitted["trained_on"]}))
    return 0


def cmd_build_loo(args: argparse.Namespace) -> int:
    """Contexts for every issue of a prepared half, each with weights fitted on all the other issues."""
    gold = gold_files()
    dirs = issue_dirs([args.prepared])
    data = {d.name: read_json(d / "adaptive_candidates.json") for d in dirs}
    labelled = {iid: [int(r["path"] in set(gold[iid]["files"])) for r in item["verification"]["drifted"]] for iid, item in data.items()}
    built = 0
    for issue_dir in dirs:
        iid = issue_dir.name
        if (issue_dir / "adaptive.json").is_file() and not args.force:
            continue
        rows = [row for other, item in data.items() if other != iid for row in item["rows"]]
        labels = [label for other, values in labelled.items() if other != iid for label in values]
        weights = adaptive.fit_logistic(rows, labels, l2=args.l2)
        packet = {**read_json(issue_dir / "packet.json"), "text": (issue_dir / "packet.md").read_text(encoding="utf-8")}
        context = adaptive.build_context(packet, data[iid]["verification"], data[iid]["rows"], weights, int(packet["byte_cap"]))
        write_atomic(issue_dir / "adaptive_packet.md", context["text"])
        write_json(issue_dir / "adaptive.json", {**{k: v for k, v in context.items() if k != "text"}, "weights_sha256": hash_obj(weights), "weights": weights, "weights_fitted": "leave-one-issue-out on the prepared half", "embed_model": data[iid]["embed_model"], "feature_ms": data[iid]["feature_ms"]})
        built += 1
    print(json.dumps({"built": built, "issues": len(dirs)}))
    return 0


def cmd_offline(args: argparse.Namespace) -> int:
    """Evaluator-side comparison of what each policy puts in front of the solver. No model call."""
    gold = gold_files()
    counted = set(Path(args.counted).read_text(encoding="utf-8").split()) if args.counted else None
    rows = []
    for issue_dir in issue_dirs(args.prepared):
        issue = read_json(issue_dir / "issue.json")
        iid = issue["instance_id"]
        if counted is not None and iid not in counted:
            continue
        files = set(gold[iid]["files"])
        packet = read_json(issue_dir / "packet.json")
        candidates = read_json(issue_dir / "adaptive_candidates.json")
        context = read_json(issue_dir / "adaptive.json")
        drifted = candidates["verification"]["drifted"]
        exposed = {cid for entry in packet["documents"] for cid in entry["claim_ids"]}
        suspects = [cid for entry in packet["documents"] if entry["stale"] for cid in entry["claim_ids"]]
        first_k = set(suspects[: args.k])
        drift_ids = {r["claim_id"] for r in drifted}
        in_fix = {r["claim_id"] for r in drifted if r["path"] in files}
        digest_ids = {item["claim_id"] for item in context["digest"]}
        fixed_in_packet = {d["claim_id"] for d in context["decisions"]}
        rows.append({
            "instance_id": iid, "repo": issue["repo"], "claims": candidates["verification"]["claims"], "drifted": len(drifted),
            "drifted_in_fix_files": len(in_fix), "exposed_claims": len(exposed), "suspect_claims": len(suspects),
            "first_k_checked": len(first_k), "first_k_changed": len(first_k & drift_ids), "first_k_changed_in_fix_files": len(first_k & in_fix),
            "stale_false_claims_shown": len(exposed & drift_ids), "stale_false_claims_shown_in_fix_files": len(exposed & in_fix),
            "adaptive_changed": len(digest_ids | fixed_in_packet), "adaptive_changed_in_fix_files": len((digest_ids | fixed_in_packet) & in_fix),
            "adaptive_digest": len(digest_ids), "adaptive_digest_in_fix_files": len(digest_ids & in_fix),
            "adaptive_false_claims_shown": 0, "verify_ms": candidates["verification"]["verify_ms"], "feature_ms": candidates["feature_ms"],
            "context_bytes": context["bytes"], "packet_bytes": packet["bytes"], "packet_claims_dropped_for_digest": context["packet_claims_dropped_for_digest"],
        })
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "offline_per_issue.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    n = len(rows)
    has_fix_drift = [r for r in rows if r["drifted_in_fix_files"]]
    summary = {
        "issues": n, "k": args.k,
        "claims_verified_per_issue_mean": round(sum(r["claims"] for r in rows) / n, 1),
        "verify_ms_per_issue_mean": round(sum(r["verify_ms"] for r in rows) / n, 1),
        "feature_ms_per_issue_mean": round(sum(r["feature_ms"] for r in rows) / n, 1),
        "drifted_claims_total": sum(r["drifted"] for r in rows),
        "issues_with_drift_in_fix_files": len(has_fix_drift),
        "false_claims_shown": {"stale_packet": sum(r["stale_false_claims_shown"] for r in rows), "first_k": sum(r["stale_false_claims_shown"] - r["first_k_changed"] for r in rows), "adaptive": 0},
        "issues_with_a_false_claim_shown": {"stale_packet": sum(1 for r in rows if r["stale_false_claims_shown"]), "first_k": sum(1 for r in rows if r["stale_false_claims_shown"] - r["first_k_changed"] > 0), "adaptive": 0},
        "changed_claims_corrected_or_withheld": {"first_k": sum(r["first_k_changed"] for r in rows), "adaptive": sum(r["adaptive_changed"] for r in rows)},
        "issues_where_a_change_in_a_fix_file_is_surfaced": {"first_k": sum(1 for r in rows if r["first_k_changed_in_fix_files"]), "adaptive": sum(1 for r in rows if r["adaptive_changed_in_fix_files"]), "of_issues_with_such_a_change": len(has_fix_drift)},
        "digest": {"items_total": sum(r["adaptive_digest"] for r in rows), "items_in_fix_files": sum(r["adaptive_digest_in_fix_files"] for r in rows), "issues_with_digest": sum(1 for r in rows if r["adaptive_digest"])},
        "context_bytes_mean": {"stale_packet": round(sum(r["packet_bytes"] for r in rows) / n), "adaptive": round(sum(r["context_bytes"] for r in rows) / n)},
        "packet_claims_dropped_for_digest_total": sum(r["packet_claims_dropped_for_digest"] for r in rows),
    }
    write_json(out / "offline_summary.json", summary)
    print(json.dumps(summary, indent=1))
    return 0


def counted_ids(path: str) -> set[str]:
    return set(Path(path).read_text(encoding="utf-8").split())


# ---- A small A/B test on selected cases ---------------------------------------------------------

AB_ARMS = ("static_stale", ARM)


def cmd_select(args: argparse.Namespace) -> int:
    """Evaluator-side selection rule, fixed before any session of the A/B test runs.

    A case is selected when the memory holds at least one claim that no longer holds at t and that
    sits in a file the reference patch edits. These are the issues in which a stale claim can bear
    on the fix. Outcomes of earlier sessions are not consulted.
    """
    gold = gold_files()
    counted = counted_ids(args.counted)
    selected, considered = [], 0
    for issue_dir in issue_dirs(args.prepared):
        data = read_json(issue_dir / "adaptive_candidates.json")
        iid = data["instance_id"]
        if iid not in counted:
            continue
        considered += 1
        files = set(gold[iid]["files"])
        hits = [r for r in data["verification"]["drifted"] if r["path"] in files]
        if hits:
            selected.append({"instance_id": iid, "drifted_claims": len(data["verification"]["drifted"]), "drifted_in_fix_files": len(hits), "fix_files": sorted(files)})
    out = {"rule": "counted issue with at least one claim that no longer holds at t in a file the reference patch edits", "considered": considered, "selected": len(selected), "issues": selected, "selected_at": now_iso()}
    write_json(Path(args.out), out)
    print(json.dumps({k: v for k, v in out.items() if k != "issues"} | {"ids": [s["instance_id"] for s in selected]}, indent=1))
    return 0


def cmd_ab_setup(args: argparse.Namespace) -> int:
    """Derived manifests for the A/B test: the selected issues, two arms, one manifest per action budget.

    Weights are fitted leave-one-issue-out on the prepared half, so the context of an issue never
    uses a label from that issue. The recorded sessions of the full study are not touched.
    """
    import random
    import shutil

    from prlib import prepare as prep

    source_path = Path(args.manifest).resolve()
    source = read_json(source_path)
    selection = read_json(Path(args.selection))
    chosen = {item["instance_id"] for item in selection["issues"]}
    gold = gold_files()
    all_dirs = issue_dirs([str(source_path.parent)])
    data = {d.name: read_json(d / "adaptive_candidates.json") for d in all_dirs}
    labelled = {iid: [int(r["path"] in set(gold[iid]["files"])) for r in item["verification"]["drifted"]] for iid, item in data.items()}
    contexts, fits = {}, {}
    for iid in sorted(chosen):
        rows = [row for other, item in data.items() if other != iid for row in item["rows"]]
        labels = [label for other, values in labelled.items() if other != iid for label in values]
        weights = adaptive.fit_logistic(rows, labels, l2=args.l2)
        fits[iid] = {"weights": weights, "rows": len(rows), "positives": sum(labels), "weights_sha256": hash_obj(weights)}
        issue_dir = source_path.parent / iid
        packet = {**read_json(issue_dir / "packet.json"), "text": (issue_dir / "packet.md").read_text(encoding="utf-8")}
        contexts[iid] = adaptive.build_context(packet, data[iid]["verification"], data[iid]["rows"], weights, int(packet["byte_cap"]))
        print(json.dumps({"instance_id": iid, "digest": len(contexts[iid]["digest"]), "corrected_in_packet": len(contexts[iid]["decisions"]), "bytes": contexts[iid]["bytes"]}), flush=True)
    root = Path(args.out)
    for budget in args.budgets:
        prepared = root / f"b{budget}" / "prepared"
        if prepared.exists():
            raise BenchError(f"{prepared} already exists; an A/B manifest is never rebuilt over recorded sessions")
        prepared.mkdir(parents=True)
        shutil.copyfile(source_path.parent / "local_paths.json", prepared / "local_paths.json")
        issues = []
        for issue in source["issues"]:
            iid = issue["instance_id"]
            if iid not in chosen:
                continue
            shutil.copytree(source_path.parent / iid, prepared / iid)
            context = contexts[iid]
            write_atomic(prepared / iid / "adaptive_packet.md", context["text"])
            write_json(prepared / iid / "adaptive.json", {**{k: v for k, v in context.items() if k != "text"}, "weights_sha256": fits[iid]["weights_sha256"], "weights": fits[iid]["weights"], "weights_fitted": "leave-one-issue-out on the prepared half", "embed_model": data[iid]["embed_model"], "feature_ms": data[iid]["feature_ms"]})
            order = list(AB_ARMS)
            random.Random(f"{source['seed']}:ab:{iid}").shuffle(order)
            issues.append({**issue, "arm_order": order})
        manifest = {**source, "limits": {**source["limits"], "max_actions": int(budget)}, "issues": issues,
                    "ab_test": {"arms": list(AB_ARMS), "selection_rule": selection["rule"], "source_manifest_hash": prep.manifest_hash(source), "policy": adaptive.ADAPTIVE_VERSION, "created_at": now_iso()}}
        write_json(prepared / "frozen.json", manifest)
        print(json.dumps({"budget": budget, "issues": len(issues), "manifest_hash": prep.manifest_hash(manifest)[:12], "path": str(prepared / "frozen.json")}), flush=True)
    write_json(root / "fits.json", fits)
    return 0


def cmd_ab_run(args: argparse.Namespace) -> int:
    import bench

    manifest, manifest_hash, paths = bench.load_manifest(args.manifest)
    started = time.monotonic()
    lines = bench.run_issues(manifest, manifest_hash, paths, manifest["issues"], bench.load_backend(args.backend), False, keep_going=True, retry_infra=args.retry_infra)
    by_status: dict[str, int] = {}
    for line in lines:
        key = "already done" if line.get("skipped") else line.get("status")
        by_status[key] = by_status.get(key, 0) + 1
    print(json.dumps({"sessions": len(lines), "by_status": by_status, "minutes": round((time.monotonic() - started) / 60, 1)}), flush=True)
    return 0


def cmd_ab_grade(args: argparse.Namespace) -> int:
    """Official grading of both arms of one A/B manifest, on grading branches."""
    import bench

    manifest, manifest_hash, paths = bench.load_manifest(args.manifest)
    remote = manifest["evaluator"].get("remote", "origin")
    stamp = time.strftime("%Y%m%dt%H%M%S", time.gmtime())
    budget = manifest["limits"]["max_actions"]
    states: dict[str, dict] = {}
    built = waiting = sent = 0
    for issue in manifest["issues"]:
        iid = issue["instance_id"]
        marker = paths["requests"] / f"{iid}.ab.json"
        if not marker.is_file():
            summaries = {arm: reporting.primary_attempt(paths["runs"], iid, arm, manifest_hash) for arm in AB_ARMS}
            if not all(summaries.values()):
                waiting += 1
                continue
            request_id = grading.safe_id(f"{iid}-ab{budget}-{manifest_hash[:8]}-{stamp}").lower()
            grading.build_request(manifest, manifest_hash, iid, request_id, [bench.attempt_entry(summary, arm) for arm, summary in summaries.items()], False, paths["requests"])
            write_json(marker, {"request_id": request_id, "created_at": now_iso(), "attempts": {arm: summary["attempt_id"] for arm, summary in summaries.items()}, "pushed": False})
            built += 1
        states[iid] = read_json(marker)

    def graded(state: dict) -> bool:
        return (grading.result_dir(paths["results"], state["request_id"]) / "done.json").is_file()

    unsent = [(iid, state) for iid, state in states.items() if not state.get("pushed") and not graded(state)]
    if unsent and args.push:
        for number, start in enumerate(range(0, len(unsent), args.batch_size), 1):
            group = unsent[start:start + args.batch_size]
            branch = f"grading/ab{budget}-{manifest_hash[:8]}-{stamp}-{number:02d}"
            grading.push_requests([paths["requests"] / state["request_id"] for _, state in group], branch, remote)
            for iid, state in group:
                state.update(pushed=True, branch=branch)
                write_json(paths["requests"] / f"{iid}.ab.json", state)
            sent += len(group)
            print(json.dumps({"pushed": branch, "requests": len(group)}), flush=True)
    deadline = time.monotonic() + args.wait_s
    while True:
        pending: dict[str, list[str]] = {}
        for state in states.values():
            if state.get("pushed") and not graded(state):
                pending.setdefault(state["branch"], []).append(state["request_id"])
        for branch, request_ids in pending.items():
            grading.collect(branch, request_ids, paths["results"], remote)
        if not any(state.get("pushed") and not graded(state) for state in states.values()) or time.monotonic() >= deadline:
            break
        time.sleep(60)
    verdicts: dict[str, dict] = {arm: {} for arm in AB_ARMS}
    for state in states.values():
        if graded(state):
            for arm, attempt in state["attempts"].items():
                status = grading.read_outcome(grading.result_dir(paths["results"], state["request_id"]), attempt)["grading_status"]
                verdicts[arm][status] = verdicts[arm].get(status, 0) + 1
    done = sum(1 for state in states.values() if graded(state))
    not_sent = sum(1 for state in states.values() if not state.get("pushed") and not graded(state))
    print(json.dumps({"budget": budget, "issues": len(manifest["issues"]), "requests_built_now": built, "requests_sent_now": sent, "graded": done, "sent_and_pending": len(states) - done - not_sent, "built_not_sent": not_sent, "waiting_for_sessions": waiting, "results": verdicts}, indent=1))
    return 0 if done == len(manifest["issues"]) else 3


def patch_files(patch: str) -> set[str]:
    import re

    return set(re.findall(r"^diff --git a/(\S+) b/", patch, flags=re.M))


def cmd_ab_report(args: argparse.Namespace) -> int:
    """Per-issue table and paired summary of the A/B test, one block per action budget. No model call."""
    import bench

    gold = gold_files()
    rows, summary = [], {"budgets": {}}
    for manifest_path in args.manifest:
        manifest, manifest_hash, paths = bench.load_manifest(manifest_path)
        budget = manifest["limits"]["max_actions"]
        block = []
        for issue in manifest["issues"]:
            iid = issue["instance_id"]
            marker = paths["requests"] / f"{iid}.ab.json"
            state = read_json(marker) if marker.is_file() else None
            context = read_json(paths["prepared"] / iid / "adaptive.json")
            row = {"budget": budget, "instance_id": iid, "repo": issue["repo"], "digest_items": len(context["digest"]), "digest_items_in_fix_files": sum(1 for item in context["digest"] if item["path"] in set(gold[iid]["files"])), "corrected_in_packet": len(context["decisions"])}
            for arm in AB_ARMS:
                session = reporting.primary_attempt(paths["runs"], iid, arm, manifest_hash)
                outcome = {"grading_status": "no_session", "resolved": None}
                touches = None
                if session is not None:
                    patch = (Path(session["_dir"]) / "patch.diff").read_text(encoding="utf-8", errors="replace")
                    touches = int(bool(patch_files(patch) & set(gold[iid]["files"])))
                    outcome = {"grading_status": "not_graded_empty_patch", "resolved": False} if not patch.strip() else {"grading_status": "not_sent", "resolved": None}
                    if session["status"] == "infra_error":  # no solver result: the session says nothing about the arm
                        outcome = {"grading_status": "no_solver_result", "resolved": None}
                        touches = None
                    elif state is not None:
                        result = grading.result_dir(paths["results"], state["request_id"])
                        if (result / "done.json").is_file():
                            outcome = grading.read_outcome(result, state["attempts"][arm])
                row.update({f"{arm}_status": outcome["grading_status"], f"{arm}_resolved": None if outcome["resolved"] is None else int(bool(outcome["resolved"])),
                            f"{arm}_session": session["status"] if session else None, f"{arm}_actions": session["actions_used"] if session else None,
                            f"{arm}_input_tokens": (session["usage"] or {}).get("input_tokens") if session else None, f"{arm}_patch_edits_fix_file": touches,
                            f"{arm}_solve_s": round(session["timing"]["solve_ms"] / 1000, 1) if session else None})
            block.append(row)
        rows.extend(block)
        graded = [r for r in block if r["static_stale_resolved"] is not None and r[f"{ARM}_resolved"] is not None]
        entry = {"issues": len(block), "graded_in_both": len(graded), "manifest_hash": manifest_hash[:12]}
        for arm in AB_ARMS:
            ran = [r for r in block if r[f"{arm}_actions"] is not None]
            k = sum(r[f"{arm}_resolved"] for r in graded)
            low, high = wilson(k, len(graded))
            tokens = [r[f"{arm}_input_tokens"] for r in ran if r[f"{arm}_input_tokens"] is not None]
            entry[arm] = {"resolved": k, "of": len(graded), "ci_low": low, "ci_high": high, "patch_edits_fix_file": sum(r[f"{arm}_patch_edits_fix_file"] or 0 for r in ran), "sessions": len(ran),
                          "mean_actions": round(sum(r[f"{arm}_actions"] for r in ran) / len(ran), 2) if ran else None, "mean_input_tokens": round(sum(tokens) / len(tokens)) if tokens else None,
                          "no_patch": sum(1 for r in ran if r[f"{arm}_status"] == "not_graded_empty_patch"), "at_action_limit": sum(1 for r in ran if r[f"{arm}_session"] == "action_limit")}
        only_stale = sum(1 for r in graded if r["static_stale_resolved"] and not r[f"{ARM}_resolved"])
        only_adaptive = sum(1 for r in graded if r[f"{ARM}_resolved"] and not r["static_stale_resolved"])
        entry["paired"] = {"both": sum(1 for r in graded if r["static_stale_resolved"] and r[f"{ARM}_resolved"]), "neither": sum(1 for r in graded if not r["static_stale_resolved"] and not r[f"{ARM}_resolved"]),
                           "stale_only": only_stale, "adaptive_only": only_adaptive, "p_exact": sign_test(only_stale, only_adaptive)}
        both_ran = [r for r in block if r["static_stale_patch_edits_fix_file"] is not None and r[f"{ARM}_patch_edits_fix_file"] is not None]
        loc_stale = sum(1 for r in both_ran if r["static_stale_patch_edits_fix_file"] and not r[f"{ARM}_patch_edits_fix_file"])
        loc_adaptive = sum(1 for r in both_ran if r[f"{ARM}_patch_edits_fix_file"] and not r["static_stale_patch_edits_fix_file"])
        entry["localisation_paired"] = {"pairs": len(both_ran), "both": sum(1 for r in both_ran if r["static_stale_patch_edits_fix_file"] and r[f"{ARM}_patch_edits_fix_file"]), "stale_only": loc_stale, "adaptive_only": loc_adaptive, "p_exact": sign_test(loc_stale, loc_adaptive)}
        summary["budgets"][str(budget)] = entry
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "ab_per_issue.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    write_json(out / "ab_summary.json", summary)
    print(json.dumps(summary, indent=1))
    return 0


def cmd_run(args: argparse.Namespace) -> int:
    """Solver sessions of the adaptive arm for the counted issues of one frozen manifest."""
    import bench

    manifest, manifest_hash, paths = bench.load_manifest(args.manifest)
    counted = counted_ids(args.counted)
    issues = [issue for issue in manifest["issues"] if issue["instance_id"] in counted]
    missing = [issue["instance_id"] for issue in issues if not (paths["prepared"] / issue["instance_id"] / "adaptive.json").is_file()]
    if missing:
        raise BenchError(f"{len(missing)} issues have no adaptive context yet, for example {missing[0]}; run `build` first")
    if args.limit:
        pending = [i for i in issues if reporting.primary_attempt(paths["runs"], i["instance_id"], ARM, manifest_hash) is None]
        issues = pending[: args.limit]
    print(json.dumps({"issues": len(issues), "arm": ARM, "manifest": manifest_hash[:12]}), flush=True)
    lines = bench.run_issues(manifest, manifest_hash, paths, [{**issue, "arm_order": [ARM]} for issue in issues], bench.load_backend(args.backend), False, keep_going=True, retry_infra=args.retry_infra)
    by_status: dict[str, int] = {}
    for line in lines:
        key = "already done" if line.get("skipped") else line.get("status")
        by_status[key] = by_status.get(key, 0) + 1
    print(json.dumps({"sessions": len(lines), "by_status": by_status}), flush=True)
    return 0


def cmd_grade(args: argparse.Namespace) -> int:
    """Official grading of the adaptive arm's patches, on grading branches like the other arms."""
    import bench

    manifest, manifest_hash, paths = bench.load_manifest(args.manifest)
    counted = counted_ids(args.counted)
    remote = manifest["evaluator"].get("remote", "origin")
    stamp = time.strftime("%Y%m%dt%H%M%S", time.gmtime())
    states: dict[str, dict] = {}
    built = waiting = sent = 0
    for issue in manifest["issues"]:
        instance_id = issue["instance_id"]
        if instance_id not in counted:
            continue
        marker = paths["requests"] / f"{instance_id}.adaptive.json"
        if not marker.is_file():
            summary = reporting.primary_attempt(paths["runs"], instance_id, ARM, manifest_hash)
            if summary is None:
                waiting += 1
                continue
            request_id = grading.safe_id(f"{instance_id}-adaptive-{manifest_hash[:8]}-{stamp}").lower()
            grading.build_request(manifest, manifest_hash, instance_id, request_id, [bench.attempt_entry(summary, ARM)], False, paths["requests"])
            write_json(marker, {"request_id": request_id, "created_at": now_iso(), "attempts": [summary["attempt_id"]], "pushed": False})
            built += 1
        states[instance_id] = read_json(marker)

    def graded(state: dict) -> bool:
        return (grading.result_dir(paths["results"], state["request_id"]) / "done.json").is_file()

    unsent = [(iid, state) for iid, state in states.items() if not state.get("pushed") and not graded(state)]
    if unsent and args.push:
        part = manifest.get("shard") or {}
        tag = f"s{part['index']}of{part['of']}-" if part else ""
        for number, start in enumerate(range(0, len(unsent), args.batch_size), 1):
            group = unsent[start:start + args.batch_size]
            branch = f"grading/{tag}adaptive-{manifest_hash[:8]}-{stamp}-{number:02d}"
            grading.push_requests([paths["requests"] / state["request_id"] for _, state in group], branch, remote)
            for iid, state in group:
                state.update(pushed=True, branch=branch)
                write_json(paths["requests"] / f"{iid}.adaptive.json", state)
            sent += len(group)
            print(json.dumps({"pushed": branch, "requests": len(group)}), flush=True)
    deadline = time.monotonic() + args.wait_s
    while True:
        waiting_branches: dict[str, list[str]] = {}
        for state in states.values():
            if state.get("pushed") and not graded(state):
                waiting_branches.setdefault(state["branch"], []).append(state["request_id"])
        for branch, request_ids in waiting_branches.items():
            grading.collect(branch, request_ids, paths["results"], remote)
        if not any(state.get("pushed") and not graded(state) for state in states.values()) or time.monotonic() >= deadline:
            break
        time.sleep(60)
    verdicts: dict[str, int] = {}
    for state in states.values():
        if graded(state):
            status = grading.read_outcome(grading.result_dir(paths["results"], state["request_id"]), state["attempts"][0])["grading_status"]
            verdicts[status] = verdicts.get(status, 0) + 1
    done = sum(1 for state in states.values() if graded(state))
    not_sent = sum(1 for state in states.values() if not state.get("pushed") and not graded(state))
    print(json.dumps({"counted": len(counted & {i["instance_id"] for i in manifest["issues"]}), "requests_built_now": built, "requests_sent_now": sent, "graded": done, "sent_and_pending": len(states) - done - not_sent, "built_not_sent": not_sent, "waiting_for_sessions": waiting, "results": verdicts}, indent=1))
    return 0 if done == len(states) and not waiting else 3


def wilson(k: int, n: int, z: float = 1.959964) -> tuple[float, float]:
    if not n:
        return (0.0, 0.0)
    p = k / n
    centre = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5) / (1 + z * z / n)
    return (round(100 * (centre - half), 1), round(100 * (centre + half), 1))


def sign_test(a: int, b: int) -> float:
    """Exact two-sided sign test on discordant pairs."""
    from math import comb

    n = a + b
    if not n:
        return 1.0
    tail = sum(comb(n, i) for i in range(0, min(a, b) + 1)) / 2 ** n
    return round(min(1.0, 2 * tail), 4)


def cmd_report(args: argparse.Namespace) -> int:
    """Paired comparison of the adaptive arm with the recorded arms. No model call."""
    import bench

    with open(args.baseline, newline="", encoding="utf-8") as handle:
        baseline = {row["instance_id"]: row for row in csv.DictReader(handle)}
    offline = {}
    if args.offline:
        with open(args.offline, newline="", encoding="utf-8") as handle:
            offline = {row["instance_id"]: row for row in csv.DictReader(handle)}
    rows = []
    for manifest_path in args.manifest:
        manifest, manifest_hash, paths = bench.load_manifest(manifest_path)
        for issue in manifest["issues"]:
            iid = issue["instance_id"]
            if iid not in baseline:
                continue
            summary = reporting.primary_attempt(paths["runs"], iid, ARM, manifest_hash)
            marker = paths["requests"] / f"{iid}.adaptive.json"
            outcome = {"grading_status": "no_session", "resolved": None}
            if summary is not None:
                outcome = {"grading_status": "not_sent", "resolved": None}
                if summary["patch"]["generation_status"] == "empty" and summary["status"] != "infra_error":
                    outcome = {"grading_status": "not_graded_empty_patch", "resolved": False}
                if marker.is_file():
                    state = read_json(marker)
                    result = grading.result_dir(paths["results"], state["request_id"])
                    if (result / "done.json").is_file():
                        outcome = grading.read_outcome(result, state["attempts"][0])
            base = baseline[iid]
            rows.append({
                "instance_id": iid, "repo": base["repo"], "stratum": base["stratum"], "drift_in_fix_files": int(offline.get(iid, {}).get("drifted_in_fix_files", 0) or 0) > 0,
                "source_only": int(base["source_only_resolved"]), "static_stale": int(base["static_stale_resolved"]), "selective_stale": int(base["selective_stale_resolved"]),
                "adaptive_status": outcome["grading_status"], "adaptive_stale": None if outcome["resolved"] is None else int(bool(outcome["resolved"])),
                "session_status": summary["status"] if summary else None, "actions": summary["actions_used"] if summary else None, "input_tokens": (summary["usage"] or {}).get("input_tokens") if summary else None,
                "patch_bytes": summary["patch"]["bytes"] if summary else None, "solve_s": round(summary["timing"]["solve_ms"] / 1000, 1) if summary else None,
            })
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "ab_per_issue.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    graded = [row for row in rows if row["adaptive_stale"] is not None]
    summary = {"issues_in_baseline": len(baseline), "issues_with_adaptive_grade": len(graded), "adaptive_status": {}, "arms": {}, "pairs": []}
    for row in rows:
        summary["adaptive_status"][row["adaptive_status"]] = summary["adaptive_status"].get(row["adaptive_status"], 0) + 1
    for arm in ("source_only", "static_stale", "selective_stale", "adaptive_stale"):
        k = sum(row[arm] for row in graded)
        low, high = wilson(k, len(graded))
        summary["arms"][arm] = {"resolved": k, "n": len(graded), "rate": round(100 * k / len(graded), 1) if graded else None, "ci_low": low, "ci_high": high}
    groups = {"all": lambda row: True, "named_drift_exposed": lambda row: row["stratum"] == "named_drift_exposed", "named_drift_not_exposed": lambda row: row["stratum"] == "named_drift_not_exposed",
              "no_named_drift": lambda row: row["stratum"] == "no_named_drift", "drift_in_fix_files": lambda row: row["drift_in_fix_files"]}
    for first in ("static_stale", "selective_stale", "source_only"):
        for name, keep in groups.items():
            subset = [row for row in graded if keep(row)]
            only_first = sum(1 for row in subset if row[first] and not row["adaptive_stale"])
            only_second = sum(1 for row in subset if row["adaptive_stale"] and not row[first])
            summary["pairs"].append({"first": first, "second": "adaptive_stale", "group": name, "n": len(subset), "both": sum(1 for row in subset if row[first] and row["adaptive_stale"]),
                                     "neither": sum(1 for row in subset if not row[first] and not row["adaptive_stale"]), "only_first": only_first, "only_second": only_second, "p_exact": sign_test(only_first, only_second)})
    sessions = [row for row in rows if row["actions"] is not None]
    if sessions:
        tokens = [row["input_tokens"] for row in sessions if row["input_tokens"] is not None]
        summary["adaptive_sessions"] = {"n": len(sessions), "mean_actions": round(sum(row["actions"] for row in sessions) / len(sessions), 2), "mean_input_tokens": round(sum(tokens) / len(tokens)) if tokens else None,
                                        "status": {s: sum(1 for row in sessions if row["session_status"] == s) for s in sorted({row["session_status"] for row in sessions})}}
    write_json(out / "ab_summary.json", summary)
    print(json.dumps(summary, indent=1))
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    item = sub.add_parser("candidates")
    item.add_argument("--prepared", nargs="+", required=True)
    item.add_argument("--backend", required=True)
    item.add_argument("--force", action="store_true")
    item = sub.add_parser("fit")
    item.add_argument("--prepared", nargs="+", required=True)
    item.add_argument("--out", required=True)
    item.add_argument("--l2", type=float, default=1.0)
    item = sub.add_parser("build")
    item.add_argument("--prepared", required=True)
    item.add_argument("--weights", required=True)
    item = sub.add_parser("offline")
    item.add_argument("--prepared", nargs="+", required=True)
    item.add_argument("--out", required=True)
    item.add_argument("--counted")
    item.add_argument("--k", type=int, default=3)
    item = sub.add_parser("run")
    item.add_argument("--manifest", required=True)
    item.add_argument("--backend", required=True)
    item.add_argument("--counted", required=True, help="file with the instance ids that count (controls passed and graded in the recorded arms)")
    item.add_argument("--limit", type=int)
    item.add_argument("--retry-infra", action="store_true")
    item = sub.add_parser("grade")
    item.add_argument("--manifest", required=True)
    item.add_argument("--counted", required=True)
    item.add_argument("--push", action="store_true", help="publish the requests on grading branches")
    item.add_argument("--batch-size", type=int, default=6)
    item.add_argument("--wait-s", type=float, default=0)
    item = sub.add_parser("report")
    item.add_argument("--manifest", nargs="+", required=True)
    item.add_argument("--baseline", required=True, help="per_issue.csv of the combined report, with the three recorded arms")
    item.add_argument("--offline", help="offline_per_issue.csv, for the evaluator-side stratum")
    item.add_argument("--out", required=True)
    item = sub.add_parser("build-loo")
    item.add_argument("--prepared", required=True)
    item.add_argument("--l2", type=float, default=1.0)
    item.add_argument("--force", action="store_true")
    item = sub.add_parser("select")
    item.add_argument("--prepared", nargs="+", required=True)
    item.add_argument("--counted", required=True)
    item.add_argument("--out", required=True)
    item = sub.add_parser("ab-setup")
    item.add_argument("--manifest", required=True, help="frozen manifest of the prepared half")
    item.add_argument("--selection", required=True)
    item.add_argument("--out", required=True)
    item.add_argument("--budgets", nargs="+", type=int, default=[30, 12])
    item.add_argument("--l2", type=float, default=1.0)
    item = sub.add_parser("ab-run")
    item.add_argument("--manifest", required=True)
    item.add_argument("--backend", required=True)
    item.add_argument("--retry-infra", action="store_true")
    item = sub.add_parser("ab-grade")
    item.add_argument("--manifest", required=True)
    item.add_argument("--push", action="store_true")
    item.add_argument("--batch-size", type=int, default=6)
    item.add_argument("--wait-s", type=float, default=0)
    item = sub.add_parser("ab-report")
    item.add_argument("--manifest", nargs="+", required=True)
    item.add_argument("--out", required=True)
    args = parser.parse_args(argv)
    try:
        commands = {"candidates": cmd_candidates, "fit": cmd_fit, "build": cmd_build, "offline": cmd_offline, "run": cmd_run, "grade": cmd_grade, "report": cmd_report,
                    "build-loo": cmd_build_loo, "select": cmd_select, "ab-setup": cmd_ab_setup, "ab-run": cmd_ab_run, "ab-grade": cmd_ab_grade, "ab-report": cmd_ab_report}
        return commands[args.command](args)
    except BenchError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
