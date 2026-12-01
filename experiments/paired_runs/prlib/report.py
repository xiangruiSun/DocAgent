"""Offline report: reads saved manifests, traces, patches and official reports. Makes no model call."""

from __future__ import annotations

import csv
import io
import json
import math
from pathlib import Path

from . import grading
from .runner import ARMS, TERMINAL
from .util import BenchError, now_iso, read_json, read_jsonl, write_atomic, write_json

READ_TOOLS = {"read_file", "search", "list_dir"}
DETAIL_LIMIT = 20
STUDY_KEYS = ("dataset", "limits", "planner", "checker", "packet", "min_age_days", "seed")
UNMEASURED = ["full current-source rebuild", "released DocAgent review-and-sync workflow", "fresh-memory arms", "rebuild amortisation for H=1,5,20"]


class ResultIndex:
    """One pass over the grader result folders: where each control and each attempt was graded."""

    def __init__(self, results_root: Path):
        self.attempts: dict[str, Path] = {}
        self.controls: dict[str, Path] = {}
        for done in sorted(results_root.glob("*/done.json")):  # sorted, so the newest folder wins
            folder = done.parent
            for outcome in folder.glob("*/outcome.json"):
                if outcome.parent.name not in (grading.BASE_CONTROL, grading.GOLD_CONTROL):
                    self.attempts[outcome.parent.name] = folder
            if (folder / grading.BASE_CONTROL).is_dir():
                instance_id = read_json(done).get("instance_id")
                if instance_id:
                    self.controls[instance_id] = folder


def find_results(results_root: Path, name: str) -> Path | None:
    """Newest grader result directory that holds this control or attempt."""
    found = [p for p in sorted(results_root.glob("*/done.json")) if (p.parent / name / "outcome.json").is_file()]
    return found[-1].parent if found else None


def primary_attempt(runs_dir: Path, instance_id: str, arm: str, manifest_hash: str) -> dict | None:
    """The first terminal attempt under this manifest. Later attempts are listed but never replace it.

    One exception: an attempt that ended with an infrastructure error (the backend could not be
    reached or crashed) says nothing about the solver, so the first attempt that ended any other
    way is used when one exists. Such retries are explicit (`run --retry-infra`) and stay on disk.
    """
    base = runs_dir / instance_id / arm
    fallback = None
    for path in sorted(base.glob("*/summary.json")) if base.is_dir() else []:
        summary = read_json(path)
        if summary["key"]["manifest_hash"] == manifest_hash and summary["status"] in TERMINAL:
            summary["_dir"] = str(path.parent)
            if summary["status"] != "infra_error":
                return summary
            fallback = fallback or summary
    return fallback


def exploration(ledger: list[dict], relevant_paths: list[str]) -> dict:
    calls = [e for e in ledger if e.get("event_type") == "tool_call"]
    reads = [e for e in calls if e.get("tool") in READ_TOOLS]
    first = None
    for index, event in enumerate(reads, 1):
        text = f"{event.get('path') or ''} {event.get('observation') or ''}"
        if relevant_paths and any(path in text for path in relevant_paths):
            first = index
            break
    planner = [e for e in reads if e.get("stage") == "planner" and e.get("tool") == "read_file" and e.get("path")]
    implementer = [e for e in reads if e.get("stage") == "implementer" and e.get("tool") == "read_file" and e.get("path")]

    def overlaps(event: dict) -> bool:
        a = event.get("range") or [0, 0]
        return any(p["path"] == event["path"] and (p.get("range") or [0, 0])[0] <= a[1] and a[0] <= (p.get("range") or [0, 0])[1] for p in planner)

    return {
        "read_actions": len(reads), "reads_until_first_relevant_source": first, "reached_relevant_source": (first is not None) if relevant_paths else None,
        "relevance_annotation": "present" if relevant_paths else "missing", "distinct_paths": len({e["path"] for e in calls if e.get("path")}),
        "implementer_reads": len(implementer), "implementer_reads_overlapping_planner": sum(1 for e in implementer if overlaps(e)),
        "handoff_overlap_ratio": round(sum(1 for e in implementer if overlaps(e)) / len(implementer), 3) if implementer else None,
        "edited_paths": sorted({e["path"] for e in calls if e.get("tool") == "replace_in_file" and e.get("ok") and e.get("path")}),
    }


def sign_test_p(first: int, second: int) -> float | None:
    """Exact two-sided sign test on the discordant pairs. None when there are none."""
    total = first + second
    if not total:
        return None
    tail = sum(math.comb(total, k) for k in range(min(first, second) + 1)) / 2**total
    return round(min(1.0, 2 * tail), 4)


def paired(items: list[dict]) -> dict:
    """Static against selective on the same issues."""
    pairs = {"both_resolved": 0, "neither_resolved": 0, "selective_only": 0, "static_only": 0, "missing": 0}
    for item in items:
        static, selective = item["arms"]["static_stale"]["outcome"], item["arms"]["selective_stale"]["outcome"]
        if "ungraded" in (static, selective) or "missing" in (static, selective):
            pairs["missing"] += 1
        elif static == selective:
            pairs["both_resolved" if static == "resolved" else "neither_resolved"] += 1
        else:
            pairs["selective_only" if selective == "resolved" else "static_only"] += 1
    complete = len(items) - pairs["missing"]
    gap = pairs["selective_only"] - pairs["static_only"]
    return {
        **pairs, "issues": len(items), "complete_pairs": complete, "paired_difference": round(gap / complete, 3) if complete else None,
        "sensitivity_if_missing_all_favour_static": round((gap - pairs["missing"]) / len(items), 3) if items else None,
        "sensitivity_if_missing_all_favour_selective": round((gap + pairs["missing"]) / len(items), 3) if items else None,
        "exact_sign_test_p": sign_test_p(pairs["selective_only"], pairs["static_only"]),
    }


def arm_totals(items: list[dict]) -> dict:
    totals = {}
    for arm in ARMS:
        cells = [item["arms"][arm] for item in items]
        ran = [c for c in cells if c.get("status") != "missing"]
        resolved = sum(1 for c in cells if c["outcome"] == "resolved")

        def total(read) -> float:
            return sum(v for v in (read(c) for c in ran) if isinstance(v, (int, float)))

        totals[arm] = {
            "issues": len(cells), "resolved": resolved, "resolve_rate": round(resolved / len(cells), 3) if cells else None,
            "unresolved_with_patch": sum(1 for c in ran if c["outcome"] == "unresolved" and c["generation_status"] == "patch"),
            "no_patch": sum(1 for c in ran if c["generation_status"] == "empty"),
            "not_graded": sum(1 for c in cells if c["outcome"] in ("ungraded", "missing")),
            "infra_error": sum(1 for c in ran if c["status"] == "infra_error"),
            "input_tokens": int(total(lambda c: c["usage"].get("input_tokens"))), "output_tokens": int(total(lambda c: c["usage"].get("output_tokens"))),
            "solve_s": round(total(lambda c: c["solve_ms"]) / 1000, 1), "actions": int(total(lambda c: c["actions_used"])), "checks": int(total(lambda c: c["counters"]["checks"])),
        }
    return totals


def summarise(issues: list[dict]) -> dict:
    """Every count in the report. Only held-out issues whose evaluator controls passed are counted."""
    held_out = [i for i in issues if i["status"] == "held_out"]
    established = [i for i in held_out if i.get("controls") and i["controls"]["ok"]]
    primary = paired(established)
    primary.update(held_out_issues=len(held_out), controls_not_established=len(held_out) - len(established))
    strata, repos = {}, {}
    for name in sorted({i.get("stratum") or "not recorded" for i in established}):
        strata[name] = paired([i for i in established if (i.get("stratum") or "not recorded") == name])
    for name in sorted({i["repo"] for i in established}):
        members = [i for i in established if i["repo"] == name]
        repos[name] = {"issues": len(members), **{arm: sum(1 for i in members if i["arms"][arm]["outcome"] == "resolved") for arm in ARMS}}
    controls = {"ok": len(established), "not_ok": sum(1 for i in held_out if i.get("controls") and not i["controls"]["ok"]), "no_report": sum(1 for i in held_out if not i.get("controls"))}
    return {"primary_paired_success": primary, "arm_totals": arm_totals(established), "by_stratum": strata, "by_repo": repos, "controls_summary": controls}


def interpretation(held_out: int) -> str:
    if held_out <= 6:
        return "Counts, paired differences and traces only. With two to six issues one result moves the estimate a lot; no population-wide speed-up or significance claim. Pilot issues are development runs and are excluded from the paired table. Performance conclusions are pending the held-out study."
    return "Counts and paired differences from one session per cell at a fixed seed and temperature 0. The static/selective comparison rests on the discordant pairs; the sign test is descriptive. Only issues whose evaluator controls passed are counted. Pilot issues are development runs and are excluded."


def build(manifest: dict, manifest_hash: str, prepared: Path, runs_dir: Path, results_root: Path, relevance: dict) -> dict:
    index = ResultIndex(results_root)
    issues = []
    for issue in manifest["issues"]:
        instance_id = issue["instance_id"]
        drift = read_json(prepared / instance_id / "drift.json")
        note = relevance.get(instance_id, {})
        relevant_claims = set(note.get("claim_ids") or [])
        eligible = [r for r in drift if r["status"] == "contradicted" and (r["claim_id"] in relevant_claims if relevant_claims else False)]
        controls = grading.control_verdict(index.controls[instance_id]) if instance_id in index.controls else None
        arms = {}
        for arm in ARMS:
            summary = primary_attempt(runs_dir, instance_id, arm, manifest_hash)
            if summary is None:
                arms[arm] = {"status": "missing", "outcome": "missing", "reason": "no terminal attempt recorded"}
                continue
            ledger = read_jsonl(Path(summary["_dir"]) / "ledger.jsonl")
            result_dir = index.attempts.get(summary["attempt_id"])
            official = grading.read_outcome(result_dir, summary["attempt_id"]) if result_dir else {"grading_status": "pending", "resolved": None, "apply_status": "not_run"}
            if summary["patch"]["generation_status"] == "empty":
                outcome, reason = "unresolved", "empty prediction: observed solver failure, not gradeable"
            elif official["grading_status"] in {"resolved", "unresolved"}:
                outcome, reason = official["grading_status"], official.get("grade_note") or "official harness report"
            elif official["grading_status"] == "patch_apply_failed":
                outcome, reason = "unresolved", "official harness could not apply the patch"
            else:
                outcome, reason = "ungraded", official["grading_status"]
            decisions = (summary.get("checks") or {}).get("decisions") or []
            exposed = set(summary["packet"]["exposed_claim_ids"])
            supported_exposed = exposed - {r["claim_id"] for r in drift}
            arms[arm] = {
                "attempt_id": summary["attempt_id"], "status": summary["status"], "is_live": summary["is_live"], "backend": {k: v for k, v in summary["backend"].items() if k != "base_url"}, "outcome": outcome, "reason": reason,
                "generation_status": summary["patch"]["generation_status"], "apply_status": official["apply_status"], "grading_status": official["grading_status"], "local_apply_check": summary["patch"]["local_apply_check"],
                "patch_bytes": summary["patch"]["bytes"], "patch_sha256": summary["patch"]["sha256"], "packet": {k: summary["packet"][k] for k in ("initial_sha256", "final_sha256", "initial_bytes", "final_bytes")},
                "actions_used": summary["actions_used"], "counters": summary["counters"], "solve_ms": summary["timing"]["solve_ms"], "usage": summary["usage"], "resources": summary["resources"],
                "trace": summary["trace"], "grading_s": official.get("elapsed_s"), "exploration": exploration(ledger, note.get("paths") or []),
                "outdated_claims": {"eligible_contradicted": len(eligible), "routed": sum(1 for r in eligible if r["routed"]), "exposed": sum(1 for r in eligible if r["claim_id"] in exposed), "corrected": sum(1 for d in decisions if d["policy_action"] == "repair" and d["claim_id"] in {r["claim_id"] for r in eligible}), "omitted_or_unresolved": sum(1 for d in decisions if d["policy_action"] == "omit" and d["claim_id"] in {r["claim_id"] for r in eligible}), "acted_upon": "needs human review of the trace", "relevance_annotation": "present" if "claim_ids" in note else "missing"},
                "checking": {"checks": len(decisions), "check_ms": (summary.get("checks") or {}).get("check_ms"), "suspect_claims": (summary.get("checks") or {}).get("suspect_claims"), "supported_exposed": len(supported_exposed) if exposed else None, "supported_rejected": sum(1 for d in decisions if d["claim_id"] in supported_exposed and d["policy_action"] != "reuse") if exposed else None, "repairs": [{"claim_id": d["claim_id"], "old": d["old_text"], "new": d["repair_text"]} for d in decisions if d["policy_action"] == "repair"]},
            }
        issues.append({"instance_id": instance_id, "status": issue["status"], "repo": issue["repo"], "stratum": issue.get("stratum"), "s": issue["s"], "t": issue["t"], "controls": controls, "arms": arms, "timing_ms": issue["timing_ms"], "packet_sha256": issue["packet_sha256"], "claims_not_supported_at_t": len(drift)})

    driver = manifest.get("driver") or {}
    evaluator = manifest.get("evaluator") or {}
    study = {**{key: manifest.get(key) for key in STUDY_KEYS}, "evaluator": {key: evaluator.get(key) for key in ("swebench_revision", "swebench_version")}, "driver": {key: driver.get(key) for key in ("helper_sha256", "builder", "checker")}, "shard": manifest.get("shard")}
    return {
        "generated_at": now_iso(), "manifest_hash": manifest_hash, "study": study, "model_calls_made_by_this_report": 0, "issues": issues, **summarise(issues),
        "unmeasured": UNMEASURED, "interpretation": interpretation(sum(1 for i in issues if i["status"] == "held_out")),
    }


def solver_models(report: dict) -> list[str]:
    """Distinct model identities seen in the recorded sessions."""
    seen = set()
    for issue in report["issues"]:
        for arm in issue["arms"].values():
            backend = arm.get("backend") or {}
            if arm.get("status") != "missing":
                seen.add(" / ".join(str(backend.get(key)) for key in ("model", "quantization", "parameter_size")))
    return sorted(seen)


def combine(reports: list[dict]) -> dict:
    """Merge the reports of disjoint shards into one and state whether they are comparable."""
    issues, owner = [], {}
    for position, report in enumerate(reports):
        for issue in report["issues"]:
            if issue["instance_id"] in owner:
                raise BenchError(f"{issue['instance_id']} is in more than one report; shards must not overlap")
            owner[issue["instance_id"]] = position
            issues.append({**issue, "manifest_hash": report.get("manifest_hash")})
    issues.sort(key=lambda item: item["instance_id"])
    checks = []

    def same(label: str, values: list) -> None:
        distinct = {json.dumps(v, sort_keys=True) for v in values}
        checks.append({"check": label, "ok": len(distinct) == 1, "detail": "same in every report" if len(distinct) == 1 else "differs: " + " | ".join(sorted(distinct))[:400]})

    studies = [report.get("study") or {} for report in reports]
    for key in STUDY_KEYS:
        same(f"study setting: {key}", [study.get(key) for study in studies])
    same("official harness revision", [study.get("evaluator") for study in studies])
    same("memory builder, checker and released helper", [study.get("driver") for study in studies])
    same("solver model (name / quantization / size)", [solver_models(report) for report in reports])
    shards = [study.get("shard") for study in studies]
    if all(shards):
        expected = {s["of"] for s in shards}
        indexes = sorted(s["index"] for s in shards)
        complete = len(expected) == 1 and indexes == list(range(1, next(iter(expected)) + 1))
        sizes = ", ".join(f"{s['index']}/{s['of']} with {len(r['issues'])} of {s.get('issues_in_shard', '?')} issues prepared" for s, r in zip(shards, reports))
        checks.append({"check": "shards cover the whole split exactly once", "ok": complete, "detail": "shard " + sizes})
        same("shard split (ids hash of every shard)", [s.get("split") for s in shards])
        cut = [f"{s['index']}/{s['of']}" for s in shards if s.get("limit")]
        checks.append({"check": "no shard was cut short with --limit", "ok": not cut, "detail": "all shards were prepared in full" if not cut else "prepared with a limit: " + ", ".join(cut)})
    live = all(arm.get("is_live") for issue in issues for arm in issue["arms"].values() if arm.get("status") != "missing")
    checks.append({"check": "every recorded session was a live model call", "ok": live, "detail": "all live" if live else "at least one session came from a fake backend"})
    return {
        "generated_at": now_iso(), "manifest_hash": None, "combined_from": [{"manifest_hash": r.get("manifest_hash"), "shard": (r.get("study") or {}).get("shard"), "issues": len(r["issues"]), "generated_at": r.get("generated_at")} for r in reports],
        "consistency": checks, "comparable": all(c["ok"] for c in checks), "model_calls_made_by_this_report": 0, "issues": issues, **summarise(issues),
        "unmeasured": UNMEASURED, "interpretation": interpretation(sum(1 for i in issues if i["status"] == "held_out")),
    }


def overview(report: dict) -> list[str]:
    issues, primary, totals = report["issues"], report["primary_paired_success"], report["arm_totals"]
    held_out = primary["held_out_issues"]
    lines = ["## Overview", "", f"Issues in this report: {len(issues)} ({held_out} held-out, {len(issues) - held_out} pilot). Evaluator controls passed for {held_out - primary['controls_not_established']} of the {held_out} held-out issues; only those are counted below.", ""]
    lines += ["| Arm | Issues | Resolved | Resolve rate | Unresolved patch | No patch | Not graded | Input tokens | Solve hours |", "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for arm, row in totals.items():
        rate = f"{100 * row['resolve_rate']:.1f}%" if row["resolve_rate"] is not None else ""
        lines.append(f"| {arm} | {row['issues']} | {row['resolved']} | {rate} | {row['unresolved_with_patch']} | {row['no_patch']} | {row['not_graded']} | {row['input_tokens']:,} | {row['solve_s'] / 3600:.2f} |")
    sign = f"exact sign test on the discordant pairs p = {primary['exact_sign_test_p']}" if primary["exact_sign_test_p"] is not None else "no discordant pair, so no sign test"
    lines += ["", "## Primary paired success (held-out issues only)", "", f"Held-out issues: {held_out}; controls not established: {primary['controls_not_established']}; complete static/selective pairs: {primary['complete_pairs']}; both {primary['both_resolved']}, neither {primary['neither_resolved']}, selective only {primary['selective_only']}, static only {primary['static_only']}, missing {primary['missing']}; paired difference {primary['paired_difference']}; {sign}.", ""]
    if any(name != "not recorded" for name in report["by_stratum"]):
        lines += ["### By stratum", "", "The stratum is fixed at preparation from the issue text and the code change, before any solver runs.", "", "| Stratum | Issues | Both | Neither | Selective only | Static only | Missing |", "|---|---:|---:|---:|---:|---:|---:|"]
        lines += [f"| {name} | {row['issues']} | {row['both_resolved']} | {row['neither_resolved']} | {row['selective_only']} | {row['static_only']} | {row['missing']} |" for name, row in report["by_stratum"].items()]
        lines.append("")
    if len(report["by_repo"]) > 1:
        lines += ["### Resolved by repository", "", "| Repository | Issues | " + " | ".join(ARMS) + " |", "|---|---:|" + "---:|" * len(ARMS)]
        lines += [f"| {name} | {row['issues']} | " + " | ".join(str(row[arm]) for arm in ARMS) + " |" for name, row in report["by_repo"].items()]
        lines.append("")
    return lines


def write(report: dict, out: Path) -> None:
    write_json(out / "report.json", report)
    table = io.StringIO()
    writer = csv.writer(table, lineterminator="\n")
    writer.writerow(["instance_id", "issue_status", "arm", "attempt_id", "live", "terminal_state", "generation", "apply", "grading", "outcome", "actions", "checks", "solve_s", "input_tokens", "output_tokens", "host_peak_used_mb", "vram_peak_mb", "reads_to_relevant", "handoff_overlap", "repo", "stratum", "controls_ok"])
    lines = ["# Paired-run report", "", f"Generated {report['generated_at']} from saved artifacts. Model calls made by this report: 0.", "", report["interpretation"], ""]
    if report.get("combined_from"):
        lines += [f"Combined from {len(report['combined_from'])} reports: " + "; ".join(f"shard {(part['shard'] or {}).get('index', '?')}/{(part['shard'] or {}).get('of', '?')} with {part['issues']} issues (manifest `{(part['manifest_hash'] or '')[:12]}`)" for part in report["combined_from"]) + ".", "", "## Are the parts comparable?", "", "**Yes: every check passed.**" if report["comparable"] else "**No: at least one check failed. Read the rows marked NO before using the combined counts.**", "", "| Check | Passed | Detail |", "|---|---|---|"]
        lines += [f"| {check['check']} | {'yes' if check['ok'] else 'NO'} | {check['detail']} |" for check in report["consistency"]]
        lines.append("")
    lines += overview(report)
    lines += ["## Issues", "", "| Issue | Role | Stratum | Controls | " + " | ".join(ARMS) + " |", "|---|---|---|---|" + "---|" * len(ARMS)]
    for issue in report["issues"]:
        controls = issue["controls"]
        lines.append(f"| {issue['instance_id']} | {issue['status']} | {issue.get('stratum') or ''} | {'no report' if not controls else 'ok' if controls['ok'] else 'NOT ok'} | " + " | ".join(issue["arms"][arm]["outcome"] for arm in ARMS) + " |")
    lines.append("")
    detailed = len(report["issues"]) <= DETAIL_LIMIT
    if not detailed:
        lines += [f"Per-arm details for {len(report['issues'])} issues are in `per_issue.csv` and `report.json`.", ""]
    for issue in report["issues"]:
        controls = issue["controls"]
        if detailed:
            lines += [f"## {issue['instance_id']} ({issue['status']})", "", f"Repository {issue['repo']}; s `{issue['s'][:12]}`, t `{issue['t'][:12]}`; stale packet `{issue['packet_sha256'][:12]}`.", ""]
            if controls:
                lines += [f"Environment controls: base **{'ok' if controls['base_control']['ok'] else 'NOT ok'}** ({controls['base_control']['grading_status']}, {len(controls['base_control']['fail_to_pass_failed'])} FAIL_TO_PASS failing), reference patch **{'ok' if controls['gold_control']['ok'] else 'NOT ok'}** ({controls['gold_control']['grading_status']}).", ""]
            else:
                lines += ["Environment controls: no official control report found.", ""]
            lines += ["| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |", "|---|---|---|---|---|---|---:|---:|---:|"]
        tail = [issue["repo"], issue.get("stratum") or "", "" if not controls else controls["ok"]]
        for arm, data in issue["arms"].items():
            if data["status"] == "missing":
                if detailed:
                    lines.append(f"| {arm} | | missing | | | missing | | | |")
                writer.writerow([issue["instance_id"], issue["status"], arm, "", "", "missing"] + [""] * 13 + tail)
                continue
            usage, resources, explore = data["usage"], data["resources"], data["exploration"]
            if detailed:
                lines.append(f"| {arm} | {'yes' if data['is_live'] else 'NO (fake)'} | {data['status']} | {data['generation_status']}, {data['patch_bytes']} B | {data['grading_status']} | **{data['outcome']}** | {data['actions_used']} | {data['counters']['checks']} | {data['solve_ms'] / 1000:.1f} |")
            writer.writerow([issue["instance_id"], issue["status"], arm, data["attempt_id"], data["is_live"], data["status"], data["generation_status"], data["apply_status"], data["grading_status"], data["outcome"], data["actions_used"], data["counters"]["checks"], round(data["solve_ms"] / 1000, 1), usage.get("input_tokens"), usage.get("output_tokens"), resources.get("host_peak_used_mb"), resources.get("vram_peak_used_mb"), explore["reads_until_first_relevant_source"], explore["handoff_overlap_ratio"]] + tail)
        if detailed:
            lines.append("")
    lines += ["Not measured in this run: " + "; ".join(report["unmeasured"]) + ".", ""]
    write_atomic(out / "summary.md", "\n".join(lines))
    write_atomic(out / "per_issue.csv", table.getvalue())
