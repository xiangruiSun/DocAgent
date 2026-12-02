"""Export the action-budget sweep on the cross-file cases for plotting.

Reads the per-session tables in results/task1_generalization/budget_sweep/ and writes
data/budget_sweep.csv and data/budget_sweep_nowarn.csv next to this script.

    python docs/figures/full_run/export_budget_sweep.py

Every session with a row in the source table is counted, as in the README of the sweep.
The checked arm is split by whether the check is charged to the action budget; the other
two arms were run once and are taken from the charged rows.
"""
from __future__ import annotations

import collections
import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SWEEP = ROOT / "results" / "task1_generalization" / "budget_sweep"
ARMS = ["source_only", "blind", "checked_charged", "checked_free"]


def read(path: Path) -> list[dict]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def write(path: Path, header: list[str], rows: list[list]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def main() -> int:
    sweep = Path(sys.argv[1]) if len(sys.argv) > 1 else SWEEP
    out = HERE / "data"

    passes: collections.Counter = collections.Counter()
    sessions: collections.Counter = collections.Counter()
    skipped = 0
    for row in read(sweep / "sessions.csv"):
        arm = row["arm"]
        charged = row["check_charged"] == "yes"
        if arm == "checked":
            arm = "checked_charged" if charged else "checked_free"
        elif not charged:
            skipped += 1
            continue
        for model in (row["model"], "all"):
            key = (model, int(row["max_actions"]), arm)
            sessions[key] += 1
            passes[key] += row["oracle"] == "pass"

    models = sorted({key[0] for key in sessions if key[0] != "all"}) + ["all"]
    budgets = sorted({key[1] for key in sessions})
    rows = [
        [model, budget, arm, passes[(model, budget, arm)], sessions[(model, budget, arm)]]
        for model in models for budget in budgets for arm in ARMS
    ]
    write(out / "budget_sweep.csv", ["model", "max_actions", "arm", "passes", "sessions"], rows)

    nw_pass: collections.Counter = collections.Counter()
    nw_n: collections.Counter = collections.Counter()
    for row in read(sweep / "sessions_nowarn.csv"):
        for model in (row["model"], "all"):
            key = (model, int(row["max_actions"]))
            nw_n[key] += 1
            nw_pass[key] += row["oracle"] == "pass"
    nw_budgets = sorted({key[1] for key in nw_n})
    rows = []
    for model in models:
        for budget in nw_budgets:
            for arm in ("source_only", "blind"):
                rows.append([model, budget, arm, passes[(model, budget, arm)], sessions[(model, budget, arm)]])
            rows.append([model, budget, "blind_no_warning", nw_pass[(model, budget)], nw_n[(model, budget)]])
    write(out / "budget_sweep_nowarn.csv", ["model", "max_actions", "arm", "passes", "sessions"], rows)

    def total(arm: str, low: int, high: int) -> str:
        p = sum(passes[("all", b, arm)] for b in budgets if low <= b <= high)
        n = sum(sessions[("all", b, arm)] for b in budgets if low <= b <= high)
        return f"{p}/{n}"

    print("budgets:", budgets, "| rows of unchanged arms in the free batch skipped:", skipped)
    for arm in ARMS:
        print(f"{arm:16s} 1-4: {total(arm, 1, 4):8s} 6-8: {total(arm, 6, 8)}")
    for arm in ("source_only", "blind"):
        p = sum(passes[("all", b, arm)] for b in nw_budgets)
        n = sum(sessions[("all", b, arm)] for b in nw_budgets)
        print(f"{arm:16s} at {nw_budgets}: {p}/{n}")
    print(f"blind_no_warning at {nw_budgets}: {sum(nw_pass[('all', b)] for b in nw_budgets)}/{sum(nw_n[('all', b)] for b in nw_budgets)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
