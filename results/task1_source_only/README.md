# Task 1: no-note control for C01 to C04

The four original cases (C01 to C04) were first run with the stale note and the checked note only
(`../task1/`). This package adds the missing control: the same four cases with no note at all, so
that all seven cases have the three arms.

## Setup

- Driver: unmodified `experiments/case_studies/cases.py` at `e14d902`, `run --arm source_only`. The
  driver and the tool loop are unchanged since the original runs.
- Manifest: `../task1/source/docagent_task1_runpod/cases.json`.
- Model: `qwen3:8b` (Q4_K_M) on Ollama 0.40.19, temperature 0, context 16384, thinking off.
- Limits: 8 visible actions and 180 seconds per session.
- Rounds: three, with seeds 20261119, 20261120 and 20261121.
- Machine: local workstation (NVIDIA RTX 4090). The stale-note and checked-note sessions of these
  cases were run earlier on a cloud GPU with Ollama 0.40.18, so the control is not from the same
  machine or batch as the arms it is compared with.

## Result

Oracle passes out of three rounds. No session received a note.

| Case | No note | Actions per round | Input tokens per round | Stale note (`../task1`) | Checked note (`../task1`) |
|---|---|---|---|---|---|
| C01 | 0/3 | 8, 8, 8 | 5691, 5691, 5691 | 0/3 | 2/3 |
| C02 | 3/3 | 4, 4, 4 | 9789, 9783, 9783 | 3/3 | 3/3 |
| C03 | 3/3 | 1, 5, 5 | 1073, 3980, 3980 | 0/3 | 3/3 |
| C04 | 3/3 | 3, 3, 3 | 2739, 2739, 2739 | 3/3 | 3/3 |

With S01 to S03 (`../task1_stale_info/`, 3 of 9), the no-note arm passes 12 of 21 sessions over the
seven cases, against 6 of 21 for the stale note and 17 of 21 for the checked note.

## Reading

- In C03 the agent with no note finds the current test path in every round, while the agent given
  the stale note repeats the old path in every round. The stale note is what causes that failure.
- In C01 the agent with no note uses all eight actions and never names the new owner. The checked
  note, which withholds the claim and points to the source file, passes two of three rounds.
- In C02 and C04 the agent passes with or without a note.
- Three rounds at temperature 0 are near-duplicates, so each cell is close to one observation.

## Files

| File | Content |
|---|---|
| `sessions.csv` | One row per session: outcome, actions, tokens, model and limits. |
| `run_info.json` | Start and end time, server version, seeds, driver commit and exit codes. |

The per-session folders (event logs, answers, patches) are not in this package because their
records contain machine-specific paths; they are with the person who ran the control.
