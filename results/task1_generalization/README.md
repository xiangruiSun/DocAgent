# Task 1 across models

Does the Task 1 result (a checked note beats a blind stale note) hold on models other than `qwen3:8b`?
This package reruns Task 1 with the unmodified driver (`experiments/case_studies/cases.py`) and the
unmodified tool-loop backend. Only the model changes. Limits are the Task 1 limits: 180 s, 8 actions,
temperature 0, seeds 20261119/20/21, three rounds, arms `source_only`, `blind`, `checked`.

Models are hosted, called through OpenRouter. `qwen3:8b` itself is not offered there, so the original
6/21 blind vs 17/21 checked result is not re-measured here.

## Result in one line

The blind-versus-checked gap does not reappear on any of the ten models tried, on the original
seven cases or on seven new cross-file cases.

## 1. Original seven cases (C01-C04, S01-S03)

Cells are oracle passes out of sessions that ran (7 cases x 3 rounds = 21).

| Model | Source only | Blind (stale note) | Checked | Mean actions (source / blind / checked) |
|---|---|---|---|---|
| `llama-3.1-8b` | 0/18 | 3/21 | 3/21 | 7.3 / 5.7 / 6.0 |
| `ministral-8b` | 17/21 | 19/21 | 18/21 | 5.1 / 4.7 / 4.2 |
| `qwen3.5-9b` | 21/21 | 20/21 | 21/21 | 5.5 / 5.0 / 4.6 |
| `qwen3-14b` | 18/21 | 14/21 | 14/21 | 3.0 / 2.0 / 2.8 |
| `qwen3-coder-30b` | 7/21 | 7/21 | 9/21 | 7.3 / 7.1 / 6.4 |
| `deepseek-v4.1-flash` | 21/21 | 21/21 | 21/21 | 4.5 / 4.0 / 4.2 |
| `qwen3.8-max` | 19/21 | 21/21 | 21/21 | 5.5 / 5.5 / 5.3 |

`llama-3.1-8b` has three sessions that failed at the provider (C01, source only).

## 2. Seven new cross-file cases (P01-P07)

In the original cases the stale claim is about the file the task edits, so one search verifies it.
The new cases move the claim to another file: the task adds code to file A that must call a function
in file B, and the note records B's old interface (a parameter that was later removed or renamed, or
a function that became a method). All changes are natural upstream commits in urllib3, Django and
sympy. Every oracle executes code. `cross_file_cases/check_oracles.py` confirms, for P03 to P07, that
a solution written against the current interface passes and one written against the note fails.

P01 and P02 were piloted on three models first. P03 to P07 were then added, and all seven cases,
their oracles and the metrics were fixed before the six-model run. No case or model was dropped afterwards.

| Model | Source only | Blind (stale note) | Checked | Mean actions (source / blind / checked) |
|---|---|---|---|---|
| `qwen3.5-9b` | 10/21 | 6/20 | 8/20 | 6.7 / 6.2 / 6.2 |
| `deepseek-v4.1-flash` | 17/21 | 17/21 | 15/21 | 6.6 / 6.0 / 4.7 |
| `qwen3.8-max` | 13/20 | 16/20 | 14/20 | 6.8 / 7.0 / 6.4 |
| `deepseek-v4-pro` | 13/21 | 9/21 | 16/21 | 4.0 / 3.9 / 4.3 |
| `grok-4.7` | 10/21 | 10/21 | 5/21 | 7.0 / 6.9 / 6.4 |
| `qwen4-max` | 20/20 | 21/21 | 21/21 | 4.3 / 4.5 / 4.1 |

`qwen3.5-9b` has two sessions that failed at the provider. A few cells of `qwen3.8-max` and
`qwen4-max` have 20 sessions instead of 21; the missing sessions left no record and were not
investigated.

## What the transcripts show

1. **Capable models verify the note themselves.** The solver prompt says the note "can be outdated,
   and the source is the authority", and the note header says the repository may have changed.
   Models that follow this search the source before using the claim, so the stale note costs them
   nothing in correctness. `qwen4-max` passes every session in every arm.
2. **Most failures are budget failures.** Sessions fail by running out of actions or time, rarely by
   writing code against the stale interface.
3. **The check costs one action.** The checked arm has 7 actions left for the solver. Several new
   cases need 7 to 8 actions, which is why `grok-4.7` drops from 10/21 blind to 5/21 checked
   (P06: 3/3 blind, 0/3 checked, all at the action limit).
4. **Omitting a claim removes a useful search key.** In C01 the blind note names `_dump_date`; the
   solver searches that name and finds the new owner. The checked note replaces the whole claim with
   "omitted", the name is gone, and weaker models search for guessed names and fail
   (`qwen3-14b` 3/3 blind, 1/3 checked; `ministral-8b` 3/3 blind, 0/3 checked).
5. **The checked arm usually uses slightly fewer actions** (last column of both tables), but the
   saving is smaller than the one action charged for the check.

`deepseek-v4-pro` is the only model whose totals favour the checked arm (9/21 blind, 16/21 checked),
but 17 of its 63 sessions were killed at the 180 s deadline, so the difference is confounded with
response latency.

## 3. Action-budget sweep

At 8 actions the arms do not differ. With the budget cut to 1 to 4 actions they do: summed over four
models, source only passes 66 of 336 sessions, the blind stale note 37, the checked note 19 when the
check costs one action, and 66 when the check is free. At 6 to 8 actions the arms are close again.
Removing the staleness warning from the prompt changes little (blind arm: 101 passes with it, 94
without, over 3, 4 and 8 actions). Details, per-budget tables and limits are in `budget_sweep/README.md`.

## 4. Ablation of the checked note

With the check outside the budget and 3 or 4 actions, the repaired note passes 56 of 168 sessions.
A note that only carries the file-level change signal passes 42, one that only carries the verdict
40, one that withholds the claim 45, the stale note 37 and no note 51. At 8 actions the levels do
not differ. Details and limits are in `ablation/README.md`.

## Limits of this package

- Notes and tasks are researcher-authored, one claim per case, as in Task 1.
- Three rounds at temperature 0 are not independent samples.
- Anthropic, OpenAI and Google models could not be called from the account used, so none is included.
- No second-human review of the new cases.

## Files

| Path | Content |
|---|---|
| `task1_models.py` | Runner: writes one backend config per model and round, calls the Task 1 driver, writes `sessions.csv`. |
| `original_cases/sessions.csv` | One row per session for section 1. |
| `cross_file_cases/cases.json` | Manifest of P01-P07 in the Task 1 schema. |
| `cross_file_cases/solutions.evaluator.json`, `check_oracles.py` | Evaluator-side oracle check. Never shown to a solver. |
| `cross_file_cases/sessions.csv` | One row per session for section 2. |
| `ablation/` | Section 4: README, `sessions.csv`, the driver change, per-session records. |
| `budget_sweep/` | Section 3: README, `sessions.csv`, the one-line driver change, per-session records. |
| `*/runs/<model>/round_0N/<case>/attempts/<id>/` | Per session: `summary.json`, `agent.events.jsonl`, `packet_final.md`, `patch.diff`. |

## Reproduce

```
export OPENROUTER_API_KEY=...
python results/task1_generalization/task1_models.py --docagent . --out OUT --models qwen4-max --cases P01 P02 P03 P04 P05 P06 P07
python results/task1_generalization/task1_models.py --out OUT --summarise-only
```

Django trees contain non-ASCII file names; set `git config --global core.quotepath false` before
running P02 to P06, otherwise the driver's tree export fails.
