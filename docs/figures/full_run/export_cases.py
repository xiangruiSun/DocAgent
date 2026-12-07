"""Export the case-study outcomes and the claim-check dispositions for plotting.

    python docs/figures/full_run/export_cases.py [RUNS_DIR ...]

Writes data/case_outcomes.csv from the session tables of the two case-study packages
(results/task1 and results/task1_stale_info). When one or more run folders of the full
SWE-bench Lite study are given, it also writes data/check_dispositions.csv from their
checks.json files, counting the first attempt of every selective session of an issue
that is listed in data/per_issue.csv.
"""
from __future__ import annotations

import collections
import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
DATA = HERE / "data"
SOURCES = [
    ROOT / "results" / "task1" / "results" / "stability" / "sessions.csv",
    ROOT / "results" / "task1_stale_info" / "results" / "stability" / "sessions.csv",
    # No-note control for C01 to C04, run later with the same driver, model and limits.
    ROOT / "results" / "task1_source_only" / "sessions.csv",
]
ARMS = ["source_only", "blind", "checked"]
CASES = ["C01", "C02", "C03", "C04", "S01", "S02", "S03"]


def read(path: Path) -> list[dict]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def write(path: Path, header: list[str], rows: list[list]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def mean(values: list[float]) -> str:
    return f"{sum(values) / len(values):.1f}" if values else ""


def cases() -> None:
    cells: dict = collections.defaultdict(lambda: {"n": 0, "pass": 0, "actions": [], "tokens": []})
    for source in SOURCES:
        if not source.exists():
            continue
        for row in read(source):
            cell = cells[(row["case"], row["arm"])]
            cell["n"] += 1
            cell["pass"] += row["oracle"] == "pass"
            if row.get("actions", "") != "":
                cell["actions"].append(float(row["actions"]))
            if row.get("input_tokens", "") not in ("", None):
                cell["tokens"].append(float(row["input_tokens"]))
    rows = []
    for case in CASES:
        for arm in ARMS:
            cell = cells.get((case, arm))
            if cell is None:
                rows.append([case, arm, "", 0, "", ""])
            else:
                rows.append([case, arm, cell["pass"], cell["n"], mean(cell["actions"]), mean(cell["tokens"])])
    write(DATA / "case_outcomes.csv", ["case_id", "arm", "passes", "sessions", "mean_actions", "mean_input_tokens"], rows)
    for arm in ARMS:
        p = sum(cells[(c, arm)]["pass"] for c in CASES if (c, arm) in cells)
        n = sum(cells[(c, arm)]["n"] for c in CASES if (c, arm) in cells)
        print(f"{arm:12s} {p}/{n}")


def dispositions(run_dirs: list[Path]) -> None:
    counted = {row["instance_id"] for row in read(DATA / "per_issue.csv")}
    counts: collections.Counter = collections.Counter()
    check_ms = 0.0
    sessions = 0
    for root in run_dirs:
        for path in root.rglob("checks.json"):
            parts = path.parts
            instance = next((p for p in parts if "__" in p and "seed" not in p), None)
            if instance not in counted or "selective_stale" not in parts or not path.parent.name.endswith("a01"):
                continue
            data = json.loads(path.read_text(encoding="utf-8"))
            sessions += 1
            for decision in data.get("decisions") or []:
                counts[(decision.get("status"), decision.get("policy_action"))] += 1
                check_ms += float(decision.get("check_ms") or 0)
    total = sum(counts.values())
    rows = [[status, action, n] for (status, action), n in sorted(counts.items(), key=lambda kv: -kv[1])]
    rows.append(["all", "mean_check_ms", f"{check_ms / total:.2f}" if total else ""])
    write(DATA / "check_dispositions.csv", ["status", "policy_action", "claims"], rows)
    print("selective sessions with a check record:", sessions, "| checks:", total, dict(counts), f"| mean ms per check: {check_ms / max(total, 1):.2f}")


if __name__ == "__main__":
    cases()
    if len(sys.argv) > 1:
        dispositions([Path(arg) for arg in sys.argv[1:]])
