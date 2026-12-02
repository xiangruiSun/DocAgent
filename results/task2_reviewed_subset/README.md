# Task 2 on a hand-reviewed subset, two hosted models

Same three arms as Task 2 (`source_only`, `static_stale`, `selective_stale`) and the unmodified
pipeline at `main` `e229122`, with the full-run budget from `study.full.json` (30 actions, 900 s,
3 claim checks). Three things differ from the full run:

| | Full run | This package |
|---|---|---|
| Issues | all 300 SWE-bench Lite issues | 15 chosen by hand review (below) |
| Gap between note and task revision | 30 days | 180 days |
| Solver | `qwen3-coder:30b`, local Ollama | `qwen/qwen4-max` and `deepseek/deepseek-v4.1-flash`, hosted (OpenRouter) |

Grading is the official SWE-bench harness 5.0.1, run locally with Docker (`grade --route local`).

## How the 15 issues were chosen

All 300 Lite issues were screened at a 180-day gap with the pipeline's own memory, router and
checker. Issues whose packet contained an outdated claim were then read by hand against the
reference patch, on the evaluator side, and kept when the outdated claim concerns the code the fix
changes. `review_round1.csv` and `review_round2.csv` hold the labels and the reason for each.
Solver outcomes were never consulted. `xarray-3364` met the rule only at a 30-day gap and was left
out so that every issue uses the same gap.

Two of the 15, `psf__requests-2317` and `psf__requests-863`, fail their controls (the reference
patch is not resolved in the official environment) and are not counted. 13 issues are counted. The
two repeat runs were prepared without them.

## Result

Resolved issues out of 13, one session per issue and arm.

| Run | Source only | Static stale | Selective |
|---|---:|---:|---:|
| `qwen4-max`, seed 20261119 | 8 | 8 | 8 |
| `deepseek-v4.1-flash`, seed 20261119 | 7 | 5 | 7 |
| `deepseek-v4.1-flash`, seed 20261120 | 6 | 8 | 6 |
| `deepseek-v4.1-flash`, seed 20261121 | 6 | 7 | 7 |

Static against selective, paired:

| Run | Both | Neither | Selective only | Static only |
|---|---:|---:|---:|---:|
| `qwen4-max` | 6 | 3 | 2 | 2 |
| `deepseek-v4.1-flash`, seed 20261119 | 5 | 6 | 2 | 0 |
| `deepseek-v4.1-flash`, seed 20261120 | 6 | 5 | 0 | 2 |
| `deepseek-v4.1-flash`, seed 20261121 | 7 | 6 | 0 | 0 |

**There is no stable difference between the arms.** The first `deepseek-v4.1-flash` run looks like
the expected effect (stale notes cost two issues, checking recovers them), but neither issue
repeats: `django__django-12700` is static-fail/selective-pass in the first run,
static-pass/selective-fail in the second and pass/pass in the third, and
`scikit-learn__scikit-learn-11040` passes in the static arm in both repeats. A difference of two
issues in a single run is inside the run-to-run variation of the solver, even at temperature 0.

## What the sessions show

- **The checker does act on relevant claims.** For example it repairs the `dummify` default of
  `lambdify` in `sympy__sympy-15011` and omits the module-level `cleanse_setting` in
  `django__django-12700`, both of which concern the fix.
- **The discordant pairs are not explained by those actions.** In `qwen4-max`:
  `django__django-12589` (selective only) had all three checked claims confirmed, so both arms saw
  the same content; in `django__django-12700` (static only) the selective patch fails for a reason
  unrelated to the omitted claim (it converts tuples to lists).
- **The static arm reads more.** Its input tokens are the highest of the three arms in all four
  runs, about 1.3 times the selective arm in three of them and level with it in the fourth.

## Limits

- 13 issues, one session per cell; the repeats exist for one model only.
- Hosted models. Anthropic, OpenAI and Google models could not be called from the account used.
- Review labels are by one person; no second annotator.
- The solver prompt and the charging of checks to the action budget are the pipeline defaults.

## Files

| Path | Content |
|---|---|
| `tasks.csv` | The 15 issues. |
| `review_round1.csv`, `review_round2.csv` | Hand-review labels for the screened candidates. |
| `study.json` | `study.full.json` with `min_age_days` 180. |
| `prepare_study.py` | Prepares and freezes a study from an explicit issue list, using `prlib` unchanged. |
| `one.sh` | Controls, three sessions and grading for one issue. Paths are those of the machine used. |
| `runs/<run>/` | `summary.md`, `per_issue.csv`, `report.json`, `frozen.json`, `screening_log.json`, `backend.json`. |

Each run used its own grader store. Attempt ids do not include the model, so two models sharing a
store would read each other's grades.
