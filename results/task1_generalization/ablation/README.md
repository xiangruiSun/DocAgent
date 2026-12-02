# Ablation of the checked note

Question: in the budget sweep a check outside the budget removes the harm of a stale note. Which
part of the checked note does that: the signal that something changed, the verdict, withholding the
claim, or the repaired text?

## Setup

Same as `../budget_sweep/`: cases P01-P07, four models, three rounds, 180 s, temperature 0, and the
check is not charged to the action budget. Budgets 3, 4 and 8. Six levels of what the agent is given:

| Level | Note the agent receives | Sessions |
|---|---|---|
| No note | nothing | from `../budget_sweep/` |
| Stale | the old claim as written | from `../budget_sweep/` |
| File signal | old claim + "the source file of this claim has changed since it was recorded; the claim was not checked" | new |
| Verdict | old claim + "checked against the current source: contradicted" (or "unresolved") | new |
| Omit | claim withheld, pointer to its file kept | new |
| Repair (full policy) | claim rewritten from the current definition | from `../budget_sweep/`, free check |

The three new levels use a driver copy that changes only the lines that render the checked note
(`cases_ablate.diff`, selected with the `ABLATE` environment variable). The file in
`experiments/case_studies/` is not modified.

## Result

Oracle passes out of sessions that ran.

| Model | Max actions | No note | Stale | File signal | Verdict | Omit | Repair |
|---|---|---|---|---|---|---|---|
| `qwen4-max` | 3 | 8/21 | 3/21 | 4/21 | 4/21 | 5/21 | 8/21 |
| `qwen4-max` | 4 | 18/21 | 15/21 | 13/21 | 16/21 | 16/21 | 17/21 |
| `qwen4-max` | 8 | 20/20 | 21/21 | 21/21 | 21/21 | 21/21 | 21/21 |
| `deepseek-v4.1-flash` | 3 | 6/21 | 4/21 | 7/21 | 4/21 | 7/21 | 8/21 |
| `deepseek-v4.1-flash` | 4 | 7/21 | 10/21 | 8/21 | 10/21 | 9/21 | 10/21 |
| `deepseek-v4.1-flash` | 8 | 17/21 | 17/21 | 16/21 | 14/21 | 13/21 | 17/21 |
| `qwen3.8-max` | 3 | 0/21 | 0/21 | 0/21 | 0/21 | 0/21 | 2/21 |
| `qwen3.8-max` | 4 | 5/21 | 3/21 | 4/21 | 4/21 | 3/21 | 6/21 |
| `qwen3.8-max` | 8 | 13/20 | 16/20 | 16/21 | 16/21 | 14/21 | 19/21 |
| `grok-4.7` | 3 | 0/21 | 0/21 | 0/21 | 0/21 | 0/21 | 1/21 |
| `grok-4.7` | 4 | 7/21 | 2/21 | 6/21 | 2/21 | 5/21 | 4/21 |
| `grok-4.7` | 8 | 10/21 | 10/21 | 11/21 | 12/21 | 10/21 | 9/21 |

Budgets 3 and 4 together (42 sessions per model and level, 168 in total):

| Model | No note | Stale | File signal | Verdict | Omit | Repair |
|---|---|---|---|---|---|---|
| `qwen4-max` | 26 | 18 | 17 | 20 | 21 | 25 |
| `deepseek-v4.1-flash` | 13 | 14 | 15 | 14 | 16 | 18 |
| `qwen3.8-max` | 5 | 3 | 4 | 4 | 3 | 8 |
| `grok-4.7` | 7 | 2 | 6 | 2 | 5 | 5 |
| Total (of 168) | 51 | 37 | 42 | 40 | 45 | 56 |

At 8 actions the totals are 60/82, 64/83, 64/84, 63/84, 58/84 and 66/84.

## Reading

1. **Repair is the part that works.** At 3 and 4 actions the repaired note passes 56 of 168; every
   other level with a note is between 37 and 45. Repair is the best note level on three models;
   on `grok-4.7` the file signal has one more pass (6 against 5).
2. **A verdict without the corrected fact does not help** (40 against 37 for the stale note). With
   this few actions the agent that is told the claim is wrong cannot afford to look up the right one.
3. **The file-level signal and withholding recover part of the loss** (42 and 45) and stay below
   no note (51).
4. **At 8 actions the levels do not differ.**

## Limits

- The differences among stale, file signal, verdict and omit (37, 42, 40, 45) are too small to
  rank these levels. No significance test was run.
- No note, stale and repair were run one day earlier on another machine than the three new levels.
- P02 is an omit case under the full policy, so it contributes nothing to repair against omit. P05
  passes almost never at 3 and 4 actions under any level.
- Seven researcher-authored cases; three rounds at temperature 0 are not independent samples.

## Files

| Path | Content |
|---|---|
| `sessions.csv` | One row per new session, with `variant` (`flag`, `verdict`, `omit`) and `max_actions`. |
| `cases_ablate.diff` | The driver change (free check plus the three variants). |
| `runs/<variant>/b<N>/<model>/round_0N/<case>/attempts/<id>/` | `summary.json`, `packet_final.md`, `patch.diff`. |

## Reproduce

```
# apply cases_ablate.diff to a copy named cases_ablate.py, then
ABLATE=verdict python results/task1_generalization/task1_models.py --docagent . --out OUT --models qwen4-max --cases P01 P02 P03 P04 P05 P06 P07 --max-actions 3 --arm checked --driver cases_ablate.py
```
