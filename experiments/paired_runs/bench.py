#!/usr/bin/env python3
"""Paired DocAgent issue-resolution benchmark (Task 2).

    python bench.py smoke   --backend fake
    python bench.py prepare --config study.json --out OUT/prepared [--instance-id ID --status pilot]
    python bench.py pilot   --config study.json --backend backend.json --out OUT/prepared
    python bench.py run     --manifest OUT/prepared/frozen.json --backend backend.json --resume [--instance-id ID | --batch]
    python bench.py grade   --manifest OUT/prepared/frozen.json --workers 1 --instance-id ID [--controls] [--push] [--wait-s N]
    python bench.py report  --manifest OUT/prepared/frozen.json --out OUT/report

Full study, split between people (see FULL_RUN.md):

    python bench.py doctor  --config study.full.json --backend backend.json [--live]
    python bench.py prepare --config study.full.json --out OUT/prepared --all --shard 1/2 [--limit N]
    python bench.py grade   --manifest OUT/prepared/frozen.json --batch --controls [--push] [--wait-s N]
    python bench.py run     --manifest OUT/prepared/frozen.json --backend backend.json --batch --require-controls [--limit N] [--retry-infra]
    python bench.py grade   --manifest OUT/prepared/frozen.json --batch [--push] [--wait-s N]
    python bench.py combine --reports A/report.json B/report.json --out OUT/combined

Standard library only. This package does not import the case-study package and
needs none of its outputs. Batch execution is opt-in: `run` without an explicit
instance refuses to start unless `--batch` is given.
"""

from __future__ import annotations

import argparse
import collections
import json
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from prlib import dataset, grading, prepare as prep, report as reporting, runner, shard  # noqa: E402
from prlib.util import EXPERIMENTS_DIR, REPO_ROOT, BenchError, expand_command, git, host_info, now_iso, read_json, remove_tree, run as run_command, write_json  # noqa: E402

WILDCARD = set("*?[]{},; \t\n")


def one_instance_id(value: str | None) -> str:
    """An explicit single id. Never a pattern, a list or a manifest path."""
    if not value or not value.strip():
        raise BenchError("an explicit instance id is required; an empty id never starts a batch")
    if WILDCARD & set(value) or value.endswith((".json", ".jsonl", ".txt")):
        raise BenchError(f"'{value}' is not a single instance id; wildcards, lists and manifests are refused here")
    return value


def load_backend(path: str) -> dict:
    if path == "fake":
        path = str(EXPERIMENTS_DIR / "backends" / "backend.fake.json")
    backend = read_json(Path(path))
    if not isinstance(backend.get("command"), list):
        raise BenchError("backend config needs 'command' as an argument array")
    return {k: v for k, v in backend.items() if not k.startswith("_")}


def layout(manifest_path: Path) -> dict:
    prepared = manifest_path.resolve().parent
    local = read_json(prepared / "local_paths.json")
    work = Path(os.environ.get("DOCAGENT_BENCH_WORK") or Path(tempfile.gettempdir()) / "docagent-bench-work")
    return {"prepared": prepared, "root": prepared.parent, "runs": prepared.parent / "runs", "requests": prepared.parent / "grading_requests", "results": Path(local["grader_store"]) / "results", "grader_store": Path(local["grader_store"]), "work": work}


def load_manifest(path: str) -> tuple[dict, str, dict]:
    manifest = read_json(Path(path))
    return manifest, prep.manifest_hash(manifest), layout(Path(path))


def prepare_shard(args: argparse.Namespace, study: dict, prepared: Path, data: dict, order: dict) -> tuple[list, dict, list, dict]:
    """Prepare every issue of one shard. No selection: an issue is left out only when it cannot be prepared."""
    index, of = shard.parse(args.shard)
    assignment = shard.assign(order["per_repo"], order["repos"], of)
    mine = shard.members(order["round_robin"], assignment, index)
    planned = mine[: args.limit] if args.limit else mine
    issues, statuses, log = [], {}, []
    for position, instance_id in enumerate(planned, 1):
        progress = {"n": f"{position}/{len(planned)}", "instance_id": instance_id}
        try:
            result = prep.prepare_or_reuse(prep.spec_from_dataset(data["public"][instance_id], study), study, prepared)
        except Exception as exc:  # one repository state that cannot be prepared must not stop the other 149
            reason = f"{type(exc).__name__}: {str(exc)[:200]}"
            log.append({"instance_id": instance_id, "order": position, "decision": f"excluded: {reason}"})
            print(json.dumps({**progress, "excluded": reason}), flush=True)
            continue
        label = prep.stratum(result["screening"])
        issues.append({**result["issue"], "stratum": label})
        statuses[instance_id] = "held_out"
        log.append({**result["screening"], "order": position, "decision": f"prepared as held_out, stratum {label}"})
        print(json.dumps({**progress, "stratum": label, "reused": bool(result.get("reused")), "prepare_s": round(result["issue"]["timing_ms"]["prepare_total"] / 1000, 1)}), flush=True)
    info = {"index": index, "of": of, "issues_in_shard": len(mine), "limit": args.limit, "split": shard.describe(order["round_robin"], assignment, of)}
    return issues, statuses, log, info


def cmd_prepare(args: argparse.Namespace) -> int:
    study = prep.load_study(Path(args.config))
    prepared = Path(args.out).resolve()
    if args.all and (prepared / "frozen.json").is_file() and not args.refreeze:
        raise BenchError(f"{prepared / 'frozen.json'} already exists. Recorded sessions and grades are tied to that manifest, so it is not rebuilt. Use another --out, or pass --refreeze if nothing has been run yet.")
    prepared.mkdir(parents=True, exist_ok=True)
    cache, store = Path(study["cache_dir"]), Path(study["grader_store"])
    write_json(prepared / "local_paths.json", {"cache_dir": str(cache), "grader_store": str(store)})
    if study.get("relevance"):
        write_json(store / "relevance.json", study["relevance"])
    data = dataset.load_split(study["dataset"]["name"], study["dataset"]["split"], study["dataset"].get("revision"), cache, store)
    if study["repos"] == "all":
        study["repos"] = sorted({row["repo"] for row in data["public"].values()})
    order = dataset.candidate_order(data["public"], study["repos"], study["seed"])
    if args.all:
        issues, statuses, log, shard_info = prepare_shard(args, study, prepared, data, order)
        write_json(prepared / "candidates.json", {**order, "dataset": data["meta"], "rule": "sorted ids, shuffled per repository with the seed, dealt round-robin", "shards": shard_info["split"]})
        write_json(prepared / "screening_log.json", {"generated_at": now_iso(), "selection_rule": "every issue of the shard that could be prepared; no issue is chosen or dropped by what a solver did", "entries": log})
        if not issues:
            raise BenchError("no issue could be prepared; see screening_log.json")
        manifest = prep.freeze(study, issues, statuses, prepared, shard_info)
        strata = collections.Counter(i["stratum"] for i in issues)
        print(json.dumps({"frozen": str(prepared / "frozen.json"), "manifest_hash": prep.manifest_hash(manifest), "shard": f"{shard_info['index']}/{shard_info['of']}", "issues_in_shard": shard_info["issues_in_shard"], "prepared": len(issues), "excluded": len(log) - len(issues), "strata": dict(strata), "split": shard_info["split"]["shards"]}, indent=2))
        return 0
    write_json(prepared / "candidates.json", {**order, "dataset": data["meta"], "rule": "sorted ids, shuffled per repository with the seed, dealt round-robin; pilot reserved first"})
    issues, statuses, log = [], {}, []
    if args.instance_id:
        instance_id = one_instance_id(args.instance_id)
        if instance_id not in data["public"]:
            raise BenchError(f"{instance_id} is not in {study['dataset']['name']} {study['dataset']['split']} at revision {study['dataset']['revision']}")
        result = prep.prepare_issue(prep.spec_from_dataset(data["public"][instance_id], study), study, prepared)
        issues.append(result["issue"])
        statuses[instance_id] = args.status
        log.append({**result["screening"], "decision": f"prepared by explicit id as {args.status}"})
    else:
        wanted = 1 + int(study["tier"]["held_out"])
        deadline = time.monotonic() + 60 * float(study["screen"]["timebox_minutes"])
        for position, instance_id in enumerate(order["round_robin"][: int(study["screen"]["max_candidates"])]):
            if len(issues) >= wanted:
                break
            if time.monotonic() > deadline:
                log.append({"instance_id": instance_id, "decision": "not screened: timebox reached"})
                continue
            try:
                result = prep.prepare_issue(prep.spec_from_dataset(data["public"][instance_id], study), study, prepared)
            except (BenchError, OSError) as exc:
                log.append({"instance_id": instance_id, "order": position, "decision": f"excluded: {str(exc)[:200]}"})
                continue
            screening = result["screening"]
            if screening["contradicted_mentioned_exposed"]:
                status = "pilot" if not issues else "held_out"
                issues.append(result["issue"])
                statuses[instance_id] = status
                decision = f"selected as {status}: an issue-named claim changed between s and t and was routed"
            elif screening["contradicted_mentioned"]:
                decision = "excluded from selection: issue-named claim changed but the router missed it (kept in this log as a router miss)"
            else:
                decision = "excluded: no issue-named claim changed between s and t"
            log.append({**screening, "order": position, "decision": decision})
    write_json(prepared / "screening_log.json", {"generated_at": now_iso(), "selection_rule": "first candidates in round-robin order with a contradicted claim that the issue names and the released router exposed; outcomes of solvers are never consulted", "entries": log})
    if not issues:
        raise BenchError("no eligible issue was prepared; see screening_log.json")
    manifest = prep.freeze(study, issues, statuses, prepared)
    print(json.dumps({"frozen": str(prepared / "frozen.json"), "manifest_hash": prep.manifest_hash(manifest), "issues": [{"instance_id": i["instance_id"], "status": statuses[i["instance_id"]], "s": i["s"][:12], "t": i["t"][:12], "packet_sha256": i["packet_sha256"][:12]} for i in issues], "screened": len(log)}, indent=2))
    return 0


def select_issues(manifest: dict, args: argparse.Namespace, statuses: tuple[str, ...] | None = None) -> list[dict]:
    if getattr(args, "instance_id", None):
        instance_id = one_instance_id(args.instance_id)
        chosen = [i for i in manifest["issues"] if i["instance_id"] == instance_id]
        if not chosen:
            raise BenchError(f"{instance_id} is not in the frozen manifest")
        return chosen
    chosen = [i for i in manifest["issues"] if statuses is None or i["status"] in statuses]
    if len(chosen) > 1 and not getattr(args, "batch", False):
        raise BenchError(f"{len(chosen)} issues selected; batch execution is opt-in, pass --batch or name one --instance-id")
    return chosen


INFRA_STREAK = 6  # two whole issues in a row with no solver result: stop instead of burning through the batch


def run_issues(manifest: dict, manifest_hash: str, paths: dict, issues: list[dict], backend: dict, new_block: bool, keep_going: bool = False, retry_infra: bool = False) -> list[dict]:
    """Run every arm of every issue in order. With keep_going, one failed session does not stop the batch."""
    summaries, streak, cell, cells = [], 0, 0, sum(len(issue["arm_order"]) for issue in issues)
    try:
        for issue in issues:
            if keep_going:  # the arms of one issue share a workspace that is verified clean before each arm; the next issue starts fresh
                runner.drop_workspace(paths["work"], paths["runs"])
            for arm in issue["arm_order"]:
                cell += 1
                started = time.monotonic()
                line = {"n": f"{cell}/{cells}", "instance_id": issue["instance_id"], "arm": arm}
                try:
                    summary = runner.run_attempt(manifest, manifest_hash, issue, arm, backend, paths["prepared"], paths["runs"], paths["work"], new_block, retry_infra, reuse_workspace=keep_going)
                except (BenchError, OSError, ValueError, subprocess.SubprocessError, tarfile.TarError) as exc:
                    if not keep_going:
                        raise
                    line.update({"status": "harness_error", "error": f"{type(exc).__name__}: {str(exc)[:300]}", "wall_s": round(time.monotonic() - started, 1)})
                else:
                    line.update({"attempt_id": summary["attempt_id"], "wall_s": round(time.monotonic() - started, 1)})
                    line.update({"skipped": True, "reason": summary["reason"]} if summary.get("skipped") else {"status": summary["status"], "live": summary["is_live"], "patch_bytes": summary["patch"]["bytes"], "actions": summary["actions_used"]})
                    if not summary.get("skipped"):
                        streak = streak + 1 if summary["status"] == "infra_error" else 0
                print(json.dumps(line), flush=True)
                summaries.append(line)
                if keep_going and streak >= INFRA_STREAK:
                    raise BenchError(f"{INFRA_STREAK} sessions in a row failed without a solver result, so the model endpoint or this host is probably not working. Check it with `bench.py doctor --backend ... --live`, then rerun the same command with --retry-infra; finished sessions are not repeated.")
    finally:
        if keep_going:
            runner.drop_workspace(paths["work"], paths["runs"])
    return summaries


def needs_session(paths: dict, manifest_hash: str, issue: dict, retry_infra: bool) -> bool:
    for arm in runner.ARMS:
        summary = reporting.primary_attempt(paths["runs"], issue["instance_id"], arm, manifest_hash)
        if summary is None or (retry_infra and summary["status"] == "infra_error"):
            return True
    return False


def cmd_run(args: argparse.Namespace) -> int:
    manifest, manifest_hash, paths = load_manifest(args.manifest)
    issues = select_issues(manifest, args, statuses=("held_out",))
    if args.require_controls:
        index = reporting.ResultIndex(paths["results"])
        passed = [i for i in issues if i["instance_id"] in index.controls and grading.control_verdict(index.controls[i["instance_id"]])["ok"]]
        print(json.dumps({"issues": len(issues), "controls_passed": len(passed), "held_back": len(issues) - len(passed), "note": "issues without a passed base and reference control are not run; grade the controls first"}), flush=True)
        issues = passed
    if args.limit:
        issues = [i for i in issues if needs_session(paths, manifest_hash, i, args.retry_infra)][: args.limit]
    lines = run_issues(manifest, manifest_hash, paths, issues, load_backend(args.backend), args.new_block, keep_going=args.batch, retry_infra=args.retry_infra)
    if args.batch:
        print(json.dumps({"sessions": len(lines), "by_status": dict(collections.Counter("already done" if line.get("skipped") else line.get("status") for line in lines))}), flush=True)
    return 0


def cmd_pilot(args: argparse.Namespace) -> int:
    manifest, manifest_hash, paths = load_manifest(str(Path(args.out) / "frozen.json"))
    pilots = [i for i in manifest["issues"] if i["status"] == "pilot"]
    if len(pilots) != 1:
        raise BenchError(f"expected exactly one pilot issue in the manifest, found {len(pilots)}")
    lines = run_issues(manifest, manifest_hash, paths, pilots, load_backend(args.backend), False)
    slowest = max((line.get("wall_s", 0) for line in lines), default=0)
    write_json(paths["root"] / "pilot_timing.json", {"cells": lines, "slowest_cell_s": slowest, "note": "budget held-out tiers with the slowest cell plus per-issue preparation and grading; reserve 20 minutes"})
    return 0


def attempt_entry(summary: dict, arm: str) -> dict:
    return {"attempt_id": summary["attempt_id"], "arm": arm, "backend_name": summary["backend"].get("name") or "backend", "patch_path": str(Path(summary["_dir"]) / "patch.diff"), "patch_sha256": summary["patch"]["sha256"]}


def grade_batch(args: argparse.Namespace, manifest: dict, manifest_hash: str, paths: dict) -> int:
    """Controls or recorded patches for every issue of the manifest: build requests, send them in groups, read reports back."""
    kind = "controls" if args.controls else "attempts"
    route = args.route or manifest["evaluator"].get("grader", "github_actions")
    remote = manifest["evaluator"].get("remote", "origin")
    stamp = time.strftime("%Y%m%dt%H%M%S", time.gmtime())
    issues = manifest["issues"][: args.limit] if args.limit else manifest["issues"]
    built = waiting_for_sessions = sent = 0
    states: dict[str, dict] = {}
    for issue in issues:
        instance_id = issue["instance_id"]
        marker = paths["requests"] / f"{instance_id}.{kind}.json"
        if not marker.is_file():
            attempts = []
            if not args.controls:
                summaries = {arm: reporting.primary_attempt(paths["runs"], instance_id, arm, manifest_hash) for arm in runner.ARMS}
                if not all(summaries.values()):
                    waiting_for_sessions += 1
                    continue
                attempts = [attempt_entry(summary, arm) for arm, summary in summaries.items()]
            request_id = grading.safe_id(f"{instance_id}-{kind}-{manifest_hash[:8]}-{stamp}").lower()
            grading.build_request(manifest, manifest_hash, instance_id, request_id, attempts, args.controls, paths["requests"])
            write_json(marker, {"request_id": request_id, "created_at": now_iso(), "attempts": [a["attempt_id"] for a in attempts], "pushed": False})
            built += 1
        states[instance_id] = read_json(marker)

    def graded(state: dict) -> bool:
        return (grading.result_dir(paths["results"], state["request_id"]) / "done.json").is_file()

    if route == "local":
        if not shutil.which("docker"):
            raise BenchError("local grading needs Docker, which is not on this host; use --route github_actions")
        for instance_id, state in states.items():
            if not graded(state):
                try:
                    grading.run_local(paths["requests"] / state["request_id"], grading.result_dir(paths["results"], state["request_id"]))
                except BenchError as exc:
                    print(json.dumps({"instance_id": instance_id, "error": str(exc)[:300]}), flush=True)
    else:
        unsent = [(instance_id, state) for instance_id, state in states.items() if not state.get("pushed") and not graded(state)]
        if unsent and args.push:
            part = manifest.get("shard") or {}
            tag = f"s{part['index']}of{part['of']}-" if part else ""
            for number, start in enumerate(range(0, len(unsent), args.batch_size), 1):
                group = unsent[start:start + args.batch_size]
                branch = f"grading/{tag}{kind}-{manifest_hash[:8]}-{stamp}-{number:02d}"
                grading.push_requests([paths["requests"] / state["request_id"] for _, state in group], branch, remote)
                for instance_id, state in group:
                    state.update(pushed=True, branch=branch)
                    write_json(paths["requests"] / f"{instance_id}.{kind}.json", state)
                sent += len(group)
                print(json.dumps({"pushed": branch, "requests": len(group)}), flush=True)
        deadline = time.monotonic() + args.wait_s
        while True:
            waiting: dict[str, list[str]] = {}
            for state in states.values():
                if state.get("pushed") and not graded(state):
                    waiting.setdefault(state.get("branch") or f"grading/{state['request_id']}", []).append(state["request_id"])
            for branch, request_ids in waiting.items():
                grading.collect(branch, request_ids, paths["results"], remote)
            if not any(state.get("pushed") and not graded(state) for state in states.values()) or time.monotonic() >= deadline:
                break
            time.sleep(60)

    verdicts: collections.Counter = collections.Counter()
    problems = []
    for instance_id, state in states.items():
        if not graded(state):
            continue
        result_dir = grading.result_dir(paths["results"], state["request_id"])
        setup_error = read_json(result_dir / "done.json").get("setup_error")
        if setup_error:
            verdicts["grader setup error"] += 1
            problems.append({"instance_id": instance_id, "setup_error": setup_error[:200]})
        elif args.controls:
            verdict = grading.control_verdict(result_dir)
            verdicts["controls passed" if verdict["ok"] else "controls NOT passed"] += 1
            if not verdict["ok"]:
                problems.append({"instance_id": instance_id, "base_control": verdict["base_control"]["grading_status"], "gold_control": verdict["gold_control"]["grading_status"]})
        else:
            verdicts.update(grading.read_outcome(result_dir, attempt)["grading_status"] for attempt in state["attempts"])
    done = sum(1 for state in states.values() if graded(state))
    not_sent = sum(1 for state in states.values() if not state.get("pushed") and not graded(state)) if route != "local" else 0
    out = {"kind": kind, "route": route, "issues": len(issues), "requests_built_now": built, "requests_sent_now": sent, "graded": done, "sent_and_pending": len(states) - done - not_sent, "built_not_sent": not_sent, "waiting_for_solver_sessions": waiting_for_sessions, "results": dict(verdicts), "problems": problems[:50]}
    if not_sent:
        out["next"] = "rerun with --push to publish the requests on grading branches"
    elif len(states) - done:
        out["next"] = "grading is still running; rerun this command later (add --wait-s 1800 to wait)"
    print(json.dumps(out, indent=2))
    return 0 if done == len(issues) else 3


def cmd_grade(args: argparse.Namespace) -> int:
    manifest, manifest_hash, paths = load_manifest(args.manifest)
    if args.workers != 1:
        raise BenchError("one grader worker per host: use --workers 1")
    if args.batch == bool(args.instance_id):
        raise BenchError("name one issue with --instance-id, or pass --batch for every issue of the manifest")
    if args.batch:
        return grade_batch(args, manifest, manifest_hash, paths)
    instance_id = one_instance_id(args.instance_id)
    route = args.route or manifest["evaluator"].get("grader", "github_actions")
    attempts = []
    if not args.controls:
        for arm in runner.ARMS:
            summary = reporting.primary_attempt(paths["runs"], instance_id, arm, manifest_hash)
            if summary and not reporting.find_results(paths["results"], summary["attempt_id"]):
                attempts.append(attempt_entry(summary, arm))
    kind = "controls" if args.controls else "attempts"
    marker = paths["requests"] / f"{instance_id}.{kind}.json"
    if marker.is_file():
        request_id = read_json(marker)["request_id"]
    else:
        if not args.controls and not attempts:
            print(json.dumps({"status": "nothing to grade: every recorded attempt already has an official outcome or none exists"}))
            return 0
        request_id = grading.safe_id(f"{instance_id}-{kind}-{manifest_hash[:8]}-{time.strftime('%Y%m%dT%H%M%S', time.gmtime())}").lower()
        grading.build_request(manifest, manifest_hash, instance_id, request_id, attempts, args.controls, paths["requests"])
        write_json(marker, {"request_id": request_id, "created_at": now_iso(), "attempts": [a["attempt_id"] for a in attempts], "pushed": False})
    request_dir = paths["requests"] / request_id
    state = read_json(marker)
    result_dir = grading.result_dir(paths["results"], request_id)
    if (result_dir / "done.json").is_file():
        status = "graded"
    elif route == "local":
        grading.run_local(request_dir, result_dir)
        status = "graded"
    else:
        if not state.get("pushed"):
            if not args.push:
                print(json.dumps({"status": "request written, not sent", "request": str(request_dir), "next": "rerun with --push to publish it on a grading branch, or copy it to a Linux host with Docker and run experiments/grader/remote_grade.py"}, indent=2))
                return 0
            state["branch"] = grading.push_request(request_dir, manifest["evaluator"].get("remote", "origin"))
            state["pushed"] = True
            write_json(marker, state)
        fetched = grading.fetch_results(request_id, paths["results"], manifest["evaluator"].get("remote", "origin"), wait_s=args.wait_s, branch=state.get("branch"))
        status = "graded" if fetched else "pending"
    out = {"request_id": request_id, "status": status, "results": str(result_dir)}
    if status == "graded":
        done = read_json(result_dir / "done.json")
        out["setup_error"] = done.get("setup_error")
        out["verdict"] = grading.control_verdict(result_dir) if args.controls else {a: grading.read_outcome(result_dir, a)["grading_status"] for a in read_json(marker)["attempts"]}
        if args.controls:
            out["verdict"].pop("environment", None)
    print(json.dumps(out, indent=2))
    return 0 if status == "graded" else 3


def cmd_report(args: argparse.Namespace) -> int:
    manifest, manifest_hash, paths = load_manifest(args.manifest)
    relevance_path = Path(args.relevance) if args.relevance else paths["grader_store"] / "relevance.json"
    relevance = read_json(relevance_path) if relevance_path.is_file() else {}
    results_root = Path(args.results) if args.results else paths["results"]
    report = reporting.build(manifest, manifest_hash, paths["prepared"], paths["runs"], results_root, relevance)
    reporting.write(report, Path(args.out))
    print(json.dumps({"report": str(Path(args.out) / "summary.md"), "model_calls": 0}, indent=2))
    return 0


def cmd_combine(args: argparse.Namespace) -> int:
    merged = reporting.combine([read_json(Path(path)) for path in args.reports])
    reporting.write(merged, Path(args.out))
    failed = [check["check"] for check in merged["consistency"] if not check["ok"]]
    print(json.dumps({"report": str(Path(args.out) / "summary.md"), "issues": len(merged["issues"]), "comparable": merged["comparable"], "failed_checks": failed, "model_calls": 0}, indent=2))
    return 0 if merged["comparable"] else 4


def http_get(url: str, headers: dict, timeout: float = 15) -> dict:
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=timeout) as response:
        return json.loads(response.read().decode("utf-8"))


def http_post(url: str, payload: dict, headers: dict, timeout: float) -> dict:
    request = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), headers={"Content-Type": "application/json", **headers})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return json.loads(response.read().decode("utf-8"))


def check_backend(backend: dict, live: bool) -> list[tuple[str, bool | None, str]]:
    """Is the model endpoint reachable, is the model there, and (with live) how fast does it answer."""
    settings = backend.get("settings") or {}
    if not settings.get("model"):
        return [("model endpoint", None, f"backend '{backend.get('name')}' makes no model call (fake or custom adapter)")]
    style, base, model = settings.get("api_style", "ollama"), str(settings.get("base_url", "http://127.0.0.1:11434")).rstrip("/"), settings["model"]
    local = any(host in base for host in ("127.0.0.1", "localhost", "[::1]"))
    key_env = settings.get("api_key_env")
    headers = {"Authorization": "Bearer " + os.environ[key_env]} if key_env and os.environ.get(key_env) else {}
    rows: list[tuple[str, bool | None, str]] = [("model endpoint", None, f"{style} API on {'this machine' if local else 'a remote host'}, model {model}")]
    if key_env:
        rows.append((f"API key in the environment variable {key_env}", bool(os.environ.get(key_env)), "set" if os.environ.get(key_env) else "not set in this shell"))
    try:
        if style == "ollama":
            names = [item.get("name") for item in http_get(base + "/api/tags", headers).get("models", [])]
            rows.append(("endpoint answers", True, f"Ollama with {len(names)} models"))
            rows.append((f"model {model} is available there", model in names or f"{model}:latest" in names, "found" if model in names or f"{model}:latest" in names else f"not found; run `ollama pull {model}` on that host"))
        else:
            names = [item.get("id") for item in http_get(base + "/models", headers).get("data", [])]
            rows.append(("endpoint answers", True, f"{len(names)} models listed"))
            rows.append((f"model {model} is listed there", model in names if names else None, "found" if model in names else "not in the list; check the model id with the provider"))
    except (OSError, ValueError, urllib.error.URLError) as exc:
        rows.append(("endpoint answers", False, f"{type(exc).__name__}: {str(exc)[:160]}"))
        return rows
    if live:
        prompt = [{"role": "user", "content": "Reply with the single word: ready"}]
        started = time.monotonic()
        try:
            if style == "ollama":
                options = {"temperature": 0, "num_predict": 16, **({"num_ctx": settings["num_ctx"]} if settings.get("num_ctx") else {})}
                data = http_post(base + "/api/chat", {"model": model, "messages": prompt, "stream": False, "think": False, "options": options}, headers, 900)
                speed = f", {data['eval_count'] / (data['eval_duration'] / 1e9):.0f} output tokens per second" if data.get("eval_duration") else ""
                where = ""
                try:
                    loaded = [m for m in http_get(base + "/api/ps", headers).get("models", []) if m.get("name") == model]
                    if loaded and loaded[0].get("size"):
                        share = loaded[0].get("size_vram", 0) / loaded[0]["size"]
                        where = f", {share:.0%} of the model on the GPU" + ("" if share > 0.95 else " (the rest runs on CPU and will be slow)")
                except (OSError, ValueError, urllib.error.URLError):
                    pass
                rows.append(("live model call", True, f"answered in {time.monotonic() - started:.1f} s including model load{speed}{where}"))
            else:
                http_post(base + "/chat/completions", {"model": model, "messages": prompt, "temperature": 0, "max_tokens": 16}, headers, 300)
                rows.append(("live model call", True, f"answered in {time.monotonic() - started:.1f} s"))
        except (OSError, ValueError, KeyError, urllib.error.URLError) as exc:
            rows.append(("live model call", False, f"{type(exc).__name__}: {str(exc)[:160]}"))
    return rows


LONGEST_RUN_FILE = 184  # experiments\out\full-1of2\runs\<32-char id>\selective_stale\<attempt id>\implementer.request.json plus a temporary suffix


def windows_path_check() -> tuple[str, bool | None, str]:
    """Windows refuses paths over 259 characters unless long paths are switched on."""
    try:
        import winreg

        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, "SYSTEM\\CurrentControlSet\\Control\\FileSystem") as key:
            if winreg.QueryValueEx(key, "LongPathsEnabled")[0] == 1:
                return ("Windows path length", True, "long paths are enabled on this machine")
    except OSError:
        pass
    longest = len(str(REPO_ROOT)) + 1 + LONGEST_RUN_FILE
    if longest <= 259:
        return ("Windows path length", True, f"the longest file of a run is about {longest} characters, under the limit of 259; keep --out as short as experiments/out/full-1of2")
    return ("Windows path length", False, f"the longest file of a run would be about {longest} characters, over the limit of 259: move the repository to a shorter folder such as C:\\src\\DocAgent, or enable long paths in Windows")


def cmd_doctor(args: argparse.Namespace) -> int:
    """What this machine can do for the study: solve, grade locally, or only orchestrate."""
    info = host_info(REPO_ROOT)
    rows: list[tuple[str, bool | None, str]] = [
        ("Python 3.10 or newer", sys.version_info >= (3, 10), info["python"]),
        ("git", bool(shutil.which("git")), shutil.which("git") or "not found"),
        ("free disk for clones and snapshots", info["disk_free_gb"] >= 20, f"{info['disk_free_gb']} GB free; plan for about 15 GB per half of the full study"),
        ("memory", None, f"{round((info['ram_total_mb'] or 0) / 1024)} GB RAM, {info['cpu_logical']} logical CPUs"),
        ("GPU on this machine", None, "; ".join(f"{g['name']}, {g['vram_total_mb'] / 1024:.0f} GB" for g in info["gpu"]) or "none found by nvidia-smi: run the model on a remote endpoint, or on CPU with a small model"),
        ("Docker for local grading", None, "found: `grade --route local` works here" if info["docker"] else "not found: grade on GitHub Actions (`grade --push`) or on another host with Docker"),
    ]
    if os.name == "nt":
        rows.append(windows_path_check())
    dirty = git(REPO_ROOT, "status", "--porcelain", "--", "experiments", ".github", check=False)
    rows.append(("pipeline code is committed", not dirty, "clean" if not dirty else "uncommitted changes under experiments/ or .github/: commit them before sending grading requests"))
    if args.config:
        study = prep.load_study(Path(args.config))
        pin = study["dataset"]
        slug = pin["name"].replace("/", "__") + f"__{pin['split']}__{pin['revision'][:12]}"
        if (Path(study["cache_dir"]) / "datasets" / slug / "meta.json").is_file():
            rows.append(("pinned dataset", True, "already in the local cache"))
        else:
            try:
                served = dataset.served_revision(pin["name"])
                rows.append(("pinned dataset", served == pin["revision"], "will be downloaded on the first prepare" if served == pin["revision"] else f"the hub now serves {served[:12]}, not the pinned {pin['revision'][:12]}: copy the dataset cache from your teammate (see FULL_RUN.md)"))
            except (OSError, ValueError, urllib.error.URLError) as exc:
                rows.append(("pinned dataset", False, f"could not reach the dataset hub: {type(exc).__name__}"))
        rows.append(("budget per session", None, f"{study['limits']['max_actions']} actions and {study['limits']['time_s']} s of wall-clock time; {study['checker']['max_checks']} claim checks"))
    if args.backend:
        rows += check_backend(load_backend(args.backend), args.live)
    for name, ok, detail in rows:
        print(f"{'ok  ' if ok else 'info' if ok is None else 'FAIL'}  {name}: {detail}")
    failed = [name for name, ok, _ in rows if ok is False]
    print(f"doctor: {'ready' if not failed else str(len(failed)) + ' problem(s) to fix: ' + '; '.join(failed)}")
    return 1 if failed else 0


SMOKE_ISSUE = "Retry ignores the method_whitelist argument in `pkg/retry.py`: passing Retry(method_whitelist=['GET']) raises TypeError. The retry backoff and pick helpers should keep working."
SMOKE_S = {
    "pkg/__init__.py": "",
    "pkg/retry.py": "DEFAULT_TOTAL = 3\n\n\ndef pick(candidates):\n    return candidates[0]\n\n\nclass Retry:\n    def __init__(self, total=3, method_whitelist=None):\n        self.total = total\n        self.methods = method_whitelist\n\n\ndef backoff(attempt, factor=0.5):\n    return factor * (2 ** attempt)\n",
    "pkg/stable.py": "def untouched(value):\n    return value\n",
}
SMOKE_T = {
    "pkg/retry.py": "DEFAULT_TOTAL = 3\n\n\ndef pick(candidates):\n    return candidates[0]\n\n\ndef pick(candidates, default=None):  # redefinition: the call shape is ambiguous\n    return candidates[0] if candidates else default\n\n\nclass Retry:\n    def __init__(self, total=3, allowed_methods=None):\n        self.total = total\n        self.methods = allowed_methods\n\n\ndef backoff(attempt, factor=0.5):\n    # comment-only change: the recorded signature still holds\n    return factor * (2 ** attempt)\n",
}


def make_fixture(root: Path) -> dict:
    """A two-commit repository: one repairable drift, one harmless edit, one ambiguous definition."""
    root.mkdir(parents=True)
    git(root, "init", "-q", "-b", "main")
    git(root, "config", "user.email", "bench@docagent.local")
    git(root, "config", "user.name", "DocAgent Bench")
    revisions = {}
    for label, files in (("s", SMOKE_S), ("t", SMOKE_T)):
        for name, text in files.items():
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text(text, encoding="utf-8", newline="\n")
        git(root, "add", "-A")
        git(root, "commit", "-q", "-m", f"fixture {label}")
        revisions[label] = git(root, "rev-parse", "HEAD")
    return {"instance_id": "fixture__retry-1", "repo": "fixture/retry", "clone": str(root), "problem_statement": SMOKE_ISSUE, **revisions, "rule": "controlled fixture, never a SWE-bench resolution"}


def cmd_smoke(args: argparse.Namespace) -> int:
    backend = load_backend(args.backend)
    capabilities = json.loads(run_command(expand_command(backend["command"]) + ["--capabilities"], check=True).stdout)
    base = Path(args.keep).resolve() if args.keep else Path(tempfile.mkdtemp(prefix="bench-smoke-"))
    if base.exists() and any(base.iterdir()):
        raise BenchError(f"smoke directory is not empty: {base}")
    try:
        study = {**prep.DEFAULTS, "cache_dir": str(base / "cache"), "grader_store": str(base / "grader_store"), "dataset": {"name": "fixture", "split": "none", "revision": "fixture"}}
        prepared = base / "prepared"
        result = prep.prepare_issue(make_fixture(base / "fixture_repo"), study, prepared)
        write_json(prepared / "local_paths.json", {"cache_dir": study["cache_dir"], "grader_store": study["grader_store"]})
        manifest = prep.freeze(study, [result["issue"]], {"fixture__retry-1": "pilot"}, prepared)
        manifest_hash = prep.manifest_hash(manifest)
        paths = layout(prepared / "frozen.json")
        paths["work"] = base / "work"
        issue = manifest["issues"][0]
        summaries = {arm: runner.run_attempt(manifest, manifest_hash, issue, arm, backend, prepared, paths["runs"], paths["work"]) for arm in issue["arm_order"]}
        again = runner.run_attempt(manifest, manifest_hash, issue, "static_stale", backend, prepared, paths["runs"], paths["work"])
        report = reporting.build(manifest, manifest_hash, prepared, paths["runs"], paths["results"], {})
        reporting.write(report, base / "report")
        source, static, selective = summaries["source_only"], summaries["static_stale"], summaries["selective_stale"]
        decisions = {d["old_text"].split("`")[1].split("(")[0].split(" ")[0]: d for d in selective["checks"]["decisions"]}
        checks = {
            "source_only receives no generated memory": source["packet"]["initial_sha256"] is None and source["generated_documents_in_workspace"] == 0 and not (paths["runs"] / issue["instance_id"] / "source_only" / source["attempt_id"] / "packet_final.md").exists(),
            "all arms start from the same clean snapshot": len({s["workspace_tree_sha256"] for s in summaries.values()}) == 1,
            "static and selective start from byte-identical stale packets": static["packet"]["initial_sha256"] == selective["packet"]["initial_sha256"] == issue["packet_sha256"],
            "static packet is passed through unchanged": static["packet"]["final_sha256"] == static["packet"]["initial_sha256"],
            "selective packet is rewritten by checks": selective["packet"]["final_sha256"] != selective["packet"]["initial_sha256"] and selective["counters"]["checks"] == 3,
            "only the selective arm runs the checker": source["counters"]["checks"] == 0 and static["counters"]["checks"] == 0,
            "ambiguous definition is unresolved and omitted": decisions["pkg.retry.pick"]["status"] == "unresolved" and decisions["pkg.retry.pick"]["policy_action"] == "omit",
            "changed signature is contradicted and repaired": decisions["pkg.retry.Retry.__init__"]["status"] == "contradicted" and "allowed_methods" in decisions["pkg.retry.Retry.__init__"]["repair_text"],
            "harmless source edit keeps a supported claim": decisions["pkg.retry.DEFAULT_TOTAL"]["status"] == "supported",
            "released file-change signal fires on the committed s..t change": result["screening"]["stale_documents_routed"] >= 1,
            "every attempt reached a recorded terminal state": all(s["status"] in runner.TERMINAL for s in summaries.values()),
            "resume makes no second call": again.get("skipped") is True,
            "report rebuilt offline with no model call": report["model_calls_made_by_this_report"] == 0 and (base / "report" / "summary.md").is_file(),
            "fake output is never counted as live": capabilities["is_live"] is not False or all(s["is_live"] is False for s in summaries.values()),
        }
        for name, ok in checks.items():
            print(f"{'PASS' if ok else 'FAIL'}  {name}")
        failed = [name for name, ok in checks.items() if not ok]
        print(f"smoke: {len(checks) - len(failed)}/{len(checks)} checks passed with backend '{backend.get('name')}' (live={capabilities['is_live']}); artifacts in {base if args.keep else 'a temporary directory (removed)'}")
        return 1 if failed else 0
    finally:
        if not args.keep:
            remove_tree(base)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    item = sub.add_parser("smoke", help="no-key end-to-end check on a controlled fixture")
    item.add_argument("--backend", default="fake")
    item.add_argument("--keep", help="keep artifacts in this empty directory")
    item = sub.add_parser("prepare", help="pin data, screen candidates, build memory and the stale packet, freeze the manifest")
    item.add_argument("--config", required=True)
    item.add_argument("--out", required=True)
    item.add_argument("--instance-id")
    item.add_argument("--status", choices=("pilot", "held_out"), default="pilot")
    item.add_argument("--all", action="store_true", help="prepare every issue of the shard instead of screening for a few")
    item.add_argument("--shard", help="K/N: this person's part of the split, for example 1/2; default is the whole list")
    item.add_argument("--limit", type=int, help="with --all: only the first N issues of the shard (a trial run)")
    item.add_argument("--refreeze", action="store_true", help="with --all: rebuild an existing frozen.json; recorded sessions under it stop counting")
    item = sub.add_parser("pilot", help="run the three arms on the single pilot issue")
    item.add_argument("--config")
    item.add_argument("--backend", required=True)
    item.add_argument("--out", required=True)
    item = sub.add_parser("run", help="run held-out issues; more than one needs --batch")
    item.add_argument("--manifest", required=True)
    item.add_argument("--backend", required=True)
    item.add_argument("--resume", action="store_true", help="default behaviour; kept for explicitness")
    item.add_argument("--instance-id")
    item.add_argument("--batch", action="store_true")
    item.add_argument("--new-block", action="store_true", help="start a separate setup block after a solver configuration change")
    item.add_argument("--require-controls", action="store_true", help="only run issues whose base and reference controls passed")
    item.add_argument("--limit", type=int, help="at most N issues that still need a session, then stop")
    item.add_argument("--retry-infra", action="store_true", help="run again the sessions that ended with an infrastructure error")
    item = sub.add_parser("grade", help="send controls or recorded patches to the official harness and read its reports")
    item.add_argument("--manifest", required=True)
    item.add_argument("--workers", type=int, default=1)
    item.add_argument("--instance-id")
    item.add_argument("--batch", action="store_true", help="every issue of the manifest instead of one")
    item.add_argument("--batch-size", type=int, default=6, help="issues per grading branch, each graded by one runner job")
    item.add_argument("--limit", type=int, help="with --batch: only the first N issues of the manifest")
    item.add_argument("--controls", action="store_true")
    item.add_argument("--route", choices=("local", "github_actions"))
    item.add_argument("--push", action="store_true", help="publish the request on a grading/<id> branch")
    item.add_argument("--wait-s", type=float, default=0)
    item = sub.add_parser("report", help="rebuild tables from saved artifacts; no model call")
    item.add_argument("--manifest", required=True)
    item.add_argument("--out", required=True)
    item.add_argument("--results", help="directory of grader result folders; default is <grader_store>/results")
    item.add_argument("--relevance", help="relevance annotation file; default is <grader_store>/relevance.json")
    item = sub.add_parser("combine", help="merge the reports of disjoint shards and check that they are comparable")
    item.add_argument("--reports", nargs="+", required=True, help="report.json of every shard")
    item.add_argument("--out", required=True)
    item = sub.add_parser("doctor", help="check what this machine can do: model endpoint, GPU, Docker, disk")
    item.add_argument("--config", help="study config, to check the dataset pin and show the budget")
    item.add_argument("--backend", help="backend config, to check the model endpoint")
    item.add_argument("--live", action="store_true", help="make one small model call and time it")
    args = parser.parse_args(argv)
    try:
        return {"smoke": cmd_smoke, "prepare": cmd_prepare, "pilot": cmd_pilot, "run": cmd_run, "grade": cmd_grade, "report": cmd_report, "combine": cmd_combine, "doctor": cmd_doctor}[args.command](args)
    except BenchError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
