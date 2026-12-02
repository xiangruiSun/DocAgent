"""Export the numbers behind the full-run figures and tables.

Reads the combined report of the full SWE-bench Lite run and writes small CSV files that
`make_figures.m` plots, plus `stats.json` with every number quoted in the paper.

    python docs/figures/full_run/export_data.py results/full_run/combined/report.json

No model is called and nothing is graded here.
"""

from __future__ import annotations

import csv
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

ARMS = ("source_only", "static_stale", "selective_stale")
STRATA = ("named_drift_exposed", "named_drift_not_exposed", "no_named_drift")
HERE = Path(__file__).resolve().parent
OUT = HERE / "data"


def wilson(k: int, n: int, z: float = 1.959964) -> tuple[float, float]:
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    centre = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return (centre - half, centre + half)


def sign_test(b: int, c: int) -> float:
    """Exact two-sided sign test on the discordant pairs (exact McNemar)."""
    n = b + c
    if n == 0:
        return 1.0
    tail = sum(math.comb(n, i) for i in range(0, min(b, c) + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def write(name: str, header: list[str], rows: list[list]) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / name, "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def main(report_path: str) -> None:
    report = json.loads(Path(report_path).read_text(encoding="utf-8"))
    issues = report["issues"] if isinstance(report["issues"], list) else list(report["issues"].values())
    counted = [i for i in issues if (i.get("controls") or {}).get("ok")]
    graded = [i for i in counted if all((i["arms"].get(a) or {}).get("grading_status") in ("resolved", "unresolved", "not_graded_empty_patch") for a in ARMS)]

    def solved(issue: dict, arm: str) -> bool:
        return issue["arms"][arm]["grading_status"] == "resolved"

    stats: dict = {"issues_total": len(issues), "controls_passed": len(counted), "controls_failed": sorted(i["instance_id"] for i in issues if i not in counted), "graded_in_all_arms": len(graded), "not_graded": sorted(i["instance_id"] for i in counted if i not in graded)}

    # Per issue.
    rows = []
    for i in graded:
        row = [i["instance_id"], i["repo"], i["stratum"]]
        for arm in ARMS:
            cell = i["arms"][arm]
            row += [int(solved(i, arm)), cell["status"], cell["actions_used"], cell["usage"]["input_tokens"], cell["usage"]["output_tokens"], round(cell["solve_ms"] / 1000, 1), cell["patch_bytes"]]
        checking = i["arms"]["selective_stale"].get("checking") or {}
        row += [checking.get("checks") or 0, len(checking.get("repairs") or [])]
        rows.append(row)
    header = ["instance_id", "repo", "stratum"]
    for arm in ARMS:
        header += [f"{arm}_{k}" for k in ("resolved", "status", "actions", "input_tokens", "output_tokens", "solve_s", "patch_bytes")]
    write("per_issue.csv", header + ["checks", "repairs"], rows)

    # Arms overall and by stratum.
    rows, stats["arms"], stats["strata"] = [], {}, {}
    for group, members in [("all", graded)] + [(s, [i for i in graded if i["stratum"] == s]) for s in STRATA]:
        for arm in ARMS:
            k, n = sum(solved(i, arm) for i in members), len(members)
            low, high = wilson(k, n)
            rows.append([group, arm, n, k, round(100 * k / n, 2), round(100 * low, 2), round(100 * high, 2)])
            target = stats["arms"] if group == "all" else stats["strata"].setdefault(group, {})
            target[arm] = {"n": n, "resolved": k, "rate": round(100 * k / n, 1), "ci95": [round(100 * low, 1), round(100 * high, 1)]}
    write("resolve_rates.csv", ["group", "arm", "n", "resolved", "rate", "ci_low", "ci_high"], rows)

    # Paired comparisons.
    rows, stats["pairs"] = [], {}
    for first, second in (("static_stale", "selective_stale"), ("source_only", "static_stale"), ("source_only", "selective_stale")):
        for group, members in [("all", graded)] + [(s, [i for i in graded if i["stratum"] == s]) for s in STRATA]:
            both = sum(solved(i, first) and solved(i, second) for i in members)
            neither = sum(not solved(i, first) and not solved(i, second) for i in members)
            only_first = sum(solved(i, first) and not solved(i, second) for i in members)
            only_second = sum(solved(i, second) and not solved(i, first) for i in members)
            p = sign_test(only_first, only_second)
            rows.append([first, second, group, len(members), both, neither, only_first, only_second, round(p, 4)])
            stats["pairs"].setdefault(f"{first}__vs__{second}", {})[group] = {"n": len(members), "both": both, "neither": neither, "only_first": only_first, "only_second": only_second, "p": round(p, 4), "difference_points": round(100 * (only_second - only_first) / len(members), 2)}
    write("pairs.csv", ["first", "second", "group", "n", "both", "neither", "only_first", "only_second", "p_exact"], rows)

    # Three-way agreement.
    pattern = Counter(tuple(int(solved(i, a)) for a in ARMS) for i in graded)
    write("patterns.csv", list(ARMS) + ["issues"], [list(k) + [v] for k, v in sorted(pattern.items(), reverse=True)])
    stats["patterns"] = {"".join(map(str, k)): v for k, v in sorted(pattern.items(), reverse=True)}
    stats["solved_by_any_arm"] = len(graded) - pattern[(0, 0, 0)]

    # Repositories.
    by_repo = defaultdict(list)
    for i in graded:
        by_repo[i["repo"]].append(i)
    rows = [[repo, len(members)] + [sum(solved(i, a) for i in members) for a in ARMS] for repo, members in sorted(by_repo.items(), key=lambda kv: -len(kv[1]))]
    write("by_repo.csv", ["repo", "issues"] + list(ARMS), rows)
    stats["by_repo"] = {r[0]: {"issues": r[1], **dict(zip(ARMS, r[2:]))} for r in rows}

    # How sessions ended, and what they cost.
    rows, stats["sessions"] = [], {}
    labels = {"completed_patch": "patch", "completed_empty": "no_patch", "action_limit": "action_limit", "budget_exhausted": "time_limit", "infra_error": "error"}
    for arm in ARMS:
        ended = Counter(labels[i["arms"][arm]["status"]] for i in graded)
        cells = [i["arms"][arm] for i in graded]
        n = len(cells)
        mean = lambda values: sum(values) / n
        tokens = sorted(c["usage"]["input_tokens"] for c in cells)
        record = {"ended": dict(ended), "mean_actions": round(mean([c["actions_used"] for c in cells]), 2), "mean_input_tokens": round(mean(tokens)), "median_input_tokens": tokens[n // 2], "mean_output_tokens": round(mean([c["usage"]["output_tokens"] for c in cells])), "mean_solve_s": round(mean([c["solve_ms"] for c in cells]) / 1000, 1), "total_input_tokens": sum(tokens), "empty_patch": sum(1 for c in cells if not c["patch_bytes"])}
        stats["sessions"][arm] = record
        rows.append([arm] + [ended.get(k, 0) for k in labels.values()] + [record["mean_actions"], record["mean_input_tokens"], record["median_input_tokens"], record["mean_solve_s"]])
    write("sessions.csv", ["arm"] + list(labels.values()) + ["mean_actions", "mean_input_tokens", "median_input_tokens", "mean_solve_s"], rows)

    # Claim checking in the selective arm.
    rows, stats["checking"] = [], {}
    for group, members in [("all", graded)] + [(s, [i for i in graded if i["stratum"] == s]) for s in STRATA]:
        checks = sum((i["arms"]["selective_stale"].get("checking") or {}).get("checks") or 0 for i in members)
        repaired = [i for i in members if (i["arms"]["selective_stale"].get("checking") or {}).get("repairs")]
        repairs = sum(len(i["arms"]["selective_stale"]["checking"]["repairs"]) for i in repaired)
        record = {"issues": len(members), "checks": checks, "repairs": repairs, "issues_with_repair": len(repaired), "of_those_static_resolved": sum(solved(i, "static_stale") for i in repaired), "of_those_selective_resolved": sum(solved(i, "selective_stale") for i in repaired)}
        stats["checking"][group] = record
        rows.append([group] + list(record.values()))
    write("checking.csv", ["group", "issues", "checks", "repairs", "issues_with_repair", "static_resolved_among_repaired", "selective_resolved_among_repaired"], rows)

    (OUT / "stats.json").write_text(json.dumps(stats, indent=1, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({k: stats[k] for k in ("controls_passed", "graded_in_all_arms", "arms", "pairs", "patterns", "checking", "sessions")}, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
