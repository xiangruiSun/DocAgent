# Action-budget sweep on the cross-file cases

Question: the cross-file cases show no difference between arms at 8 actions. Does a difference
appear when the solver has too few actions to verify the note itself?

## Setup

- Cases P01-P07 (`../cross_file_cases/cases.json`), three rounds, 180 s, temperature 0.
- Models: `qwen4-max`, `deepseek-v4.1-flash`, `qwen3.8-max`, `grok-4.7`.
- `--max-actions` 1, 2, 3, 4, 6, 8. The solver prompt states the budget. `finish` is not an action.
- Two versions of the checked arm:
  - **charged**: the unmodified driver, where the check takes one action from the solver.
  - **free**: a copy of the driver with one line changed so the check takes no action
    (`cases_freecheck.diff`). Only the checked arm was run with it; the other two arms are
    identical in both versions. The file in `experiments/case_studies/` is not modified.
- The 8-action charged rows are the sessions already reported in `../cross_file_cases/`.

## Result

Oracle passes out of sessions that ran.

| Model | Max actions | Source only | Blind (stale note) | Checked, charged | Checked, free |
|---|---|---|---|---|---|
| `qwen4-max` | 1 | 2/21 | 0/21 | 0/21 | 2/21 |
| `qwen4-max` | 2 | 4/21 | 0/21 | 0/21 | 3/21 |
| `qwen4-max` | 3 | 8/21 | 3/21 | 3/21 | 8/21 |
| `qwen4-max` | 4 | 18/21 | 15/21 | 7/21 | 17/21 |
| `qwen4-max` | 6 | 21/21 | 21/21 | 20/21 | 21/21 |
| `qwen4-max` | 8 | 20/20 | 21/21 | 21/21 | 21/21 |
| `deepseek-v4.1-flash` | 1 | 1/21 | 0/21 | 0/21 | 0/21 |
| `deepseek-v4.1-flash` | 2 | 0/21 | 0/21 | 0/21 | 0/21 |
| `deepseek-v4.1-flash` | 3 | 6/21 | 4/21 | 1/21 | 8/21 |
| `deepseek-v4.1-flash` | 4 | 7/21 | 10/21 | 6/21 | 10/21 |
| `deepseek-v4.1-flash` | 6 | 15/20 | 13/20 | 14/21 | 17/21 |
| `deepseek-v4.1-flash` | 8 | 17/21 | 17/21 | 15/21 | 17/21 |
| `qwen3.8-max` | 1 | 4/21 | 0/21 | 0/21 | 0/21 |
| `qwen3.8-max` | 2 | 1/21 | 0/22 | 1/22 | 2/21 |
| `qwen3.8-max` | 3 | 0/21 | 0/21 | 1/21 | 2/21 |
| `qwen3.8-max` | 4 | 5/21 | 3/21 | 0/21 | 6/21 |
| `qwen3.8-max` | 6 | 10/21 | 11/21 | 11/21 | 10/21 |
| `qwen3.8-max` | 8 | 13/20 | 16/20 | 14/20 | 19/21 |
| `grok-4.7` | 1 | 0/21 | 0/21 | 0/21 | 1/21 |
| `grok-4.7` | 2 | 3/21 | 0/21 | 0/21 | 2/21 |
| `grok-4.7` | 3 | 0/21 | 0/21 | 0/21 | 1/21 |
| `grok-4.7` | 4 | 7/21 | 2/21 | 0/21 | 4/21 |
| `grok-4.7` | 6 | 8/21 | 7/21 | 6/21 | 4/21 |
| `grok-4.7` | 8 | 10/21 | 10/21 | 5/21 | 9/21 |

Summed over budgets 1 to 4 (84 sessions per model and arm):

| Model | Source only | Blind (stale note) | Checked, charged | Checked, free |
|---|---|---|---|---|
| `qwen4-max` | 32 | 18 | 10 | 30 |
| `deepseek-v4.1-flash` | 14 | 14 | 7 | 18 |
| `qwen3.8-max` | 10 | 3 | 2 | 10 |
| `grok-4.7` | 10 | 2 | 0 | 8 |
| Total (of 336) | 66 | 37 | 19 | 66 |

## Reading

1. **With 1 to 4 actions the stale note hurts.** Blind is below source only on three models and
   equal on `deepseek-v4.1-flash` (37 against 66 in total).
2. **A check that costs nothing removes the damage.** Free-checked is above blind on all four models
   and equals source only in total (66). It does not exceed source only.
3. **A check that costs one action is the worst arm at these budgets.** Charged-checked is below
   blind on all four models (19 in total). At budget 1 this arm leaves the solver no action at all.
4. **With 6 to 8 actions the arms are close** on `qwen4-max`, `deepseek-v4.1-flash` and `qwen3.8-max`.
   `grok-4.7` is the exception: its free-checked arm is low at 6 actions (4/21).

So on these cases a checked note pays off only when the solver's budget is tight and the check is
not taken from that budget.

## Staleness warning on and off

The solver prompt says the note "can be outdated, and the source is the authority", and the note
header says "The repository may have changed since." A driver copy without these two sentences
(`cases_nowarn.diff`) was run on the blind arm only, at 3, 4 and 8 actions.

| Model | Max actions | Source only | Blind, with warning | Blind, no warning |
|---|---|---|---|---|
| `qwen4-max` | 3 | 8/21 | 3/21 | 3/21 |
| `qwen4-max` | 4 | 18/21 | 15/21 | 15/21 |
| `qwen4-max` | 8 | 20/20 | 21/21 | 21/21 |
| `deepseek-v4.1-flash` | 3 | 6/21 | 4/21 | 4/21 |
| `deepseek-v4.1-flash` | 4 | 7/21 | 10/21 | 9/21 |
| `deepseek-v4.1-flash` | 8 | 17/21 | 17/21 | 14/21 |
| `qwen3.8-max` | 3 | 0/21 | 0/21 | 0/21 |
| `qwen3.8-max` | 4 | 5/21 | 3/21 | 2/21 |
| `qwen3.8-max` | 8 | 13/20 | 16/20 | 18/21 |
| `grok-4.7` | 3 | 0/21 | 0/21 | 0/21 |
| `grok-4.7` | 4 | 7/21 | 2/21 | 3/21 |
| `grok-4.7` | 8 | 10/21 | 10/21 | 5/21 |
| Total | | 111/250 | 101/251 | 94/252 |

Removing the warning changes little: 101 passes with it, 94 without. `qwen4-max` is identical in
all three budgets. The only large cell difference is `grok-4.7` at 8 actions (10/21 to 5/21), and
`qwen3.8-max` moves the other way. The warning sentences are therefore not what protects the
capable models from the stale note at 8 actions.

## Limits

- Seven researcher-authored cases; three rounds at temperature 0 are not independent samples. No
  significance test was run.
- The free-checked sessions were run with a separate driver copy, in the same batch but as separate
  invocations from the other three arms.
- One cell has 22 sessions (a repeated session) and three have 20 (sessions that left no record).
- Budgets of 1 to 4 actions are far below what these cases need (about 4 to 7), so absolute pass
  rates there are low for every arm.

## Files

| Path | Content |
|---|---|
| `sessions.csv` | One row per session, with `check_charged` and `max_actions`. |
| `cases_freecheck.diff` | The one-line change that makes the check free. |
| `sessions_nowarn.csv`, `cases_nowarn.diff`, `runs/nowarn/` | The no-warning blind sessions and the two-sentence change. |
| `runs/{charged,free}/b<N>/<model>/round_0N/<case>/attempts/<id>/` | `summary.json`, `packet_final.md`, `patch.diff`. |

## Reproduce

```
python results/task1_generalization/task1_models.py --docagent . --out OUT --models qwen4-max --cases P01 P02 P03 P04 P05 P06 P07 --max-actions 3
# free check: apply cases_freecheck.diff to a copy named cases_freecheck.py, then
python results/task1_generalization/task1_models.py --docagent . --out OUT_FREE --models qwen4-max --cases P01 P02 P03 P04 P05 P06 P07 --max-actions 3 --arm checked --driver cases_freecheck.py
```
