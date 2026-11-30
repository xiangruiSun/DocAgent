# Task 1 stale-information track: three repair cases

Three extra case studies in the Task 1 format. Each one has a stored note that is wrong at the current
revision and that the experimental checker can **repair** from current source. The original four
cases (C01 to C04) had one repair case, and in it the stale note did not matter. These three ask the
narrower question: when the stored information is stale and the task depends on it, what happens
with blind reuse, with checked reuse, and with no note at all?

**Status:** all 27 sessions ran live; source evidence and oracles were checked before any session.
**The independent second-human review is pending** (see `REVIEWER_FORM_PENDING.md`).

## Results

Model `qwen3:8b` (Q4_K_M) through Ollama 0.40.19, temperature 0, seeds 20261119/20/21, 180 s and
8 visible actions per session: the Task 1 settings. Three rounds, three arms.

| Case | Stale note | Checker | Source only | Blind | Checked |
|---|---|---|---:|---:|---:|
| **S01** urllib3, removed keyword | `Retry` accepts `method_whitelist` | contradicted, repaired with the current signature | 0/3 | 0/3 | **3/3** |
| **S02** Werkzeug, changed default | `DEFAULT_PBKDF2_ITERATIONS` is `260000` | contradicted, repaired to `600000` | 3/3 | 0/3 | **3/3** |
| **S03** Werkzeug, moved function | `host_is_trusted` is implemented in `wsgi.py` | contradicted, repaired to "imported from `.sansio.utils`" | 0/3 | 0/3 | 0/3 |

Blind against checked over the nine pairs: six improved, three both-fail, no regression. This is a
description of three hand-picked cases, not a rate.

### What each case shows

- **S01: the repaired note fixed an error that both controls made.** Blind wrote
  `Retry(3, method_whitelist=frozenset(['GET', 'HEAD']))`, which raises `TypeError` at this revision.
  The source-only session, with no note at all, wrote the same line: it searched for the assignment
  and edited it without reading the constructor. Checked received the current signature and wrote
  `Retry(total=3, allowed_methods={'GET', 'HEAD'})`, which passes. All three arms used two actions.
  The source-only result is consistent with the model carrying the old API from training; the trace
  shows what it wrote, not why.
- **S02: the repaired note gave the right answer at the lowest cost.** Blind answered `260000` from
  the note with no source read. Checked answered `600000` from the repaired note, also with no read
  (about 610 input tokens). Source only reached `600000` after two reads (about 1,760 input tokens).
  Here checking beats blind reuse on correctness and matches source-only at roughly a third of the
  input tokens.
- **S03: the repaired note fixed where the agent worked, and the patch was still wrong.** Blind
  repeated one search confined to `wsgi.py` eight times and never edited. Source only found
  `sansio/utils.py` but spent its remaining actions re-reading and never edited. Checked went to the
  real owner and edited it in three actions, in all three rounds. Its edit
  (`if ref == "*" or ref.startswith(".")`) does not implement the wildcard, so the oracle fails.
  The failure is in the model's code, not in the memory. It is recorded as a failure.

| Measure (mean over 3 rounds) | Arm | S01 | S02 | S03 |
|---|---|---:|---:|---:|
| Visible actions | source only / blind / checked | 2 / 2 / 2 | 2 / 0 / 0 | 8 / 8 / 3 |
| Input tokens | source only / blind / checked | 2,066 / 2,333 / 2,803 | 1,760 / 623 / 609 | 20,550 / 7,507 / 5,063 |
| Edited the current owner file | source only / blind / checked | 3 / 3 / 3 | n/a | 0 / 0 / 3 |

## Limits you should state with these results

- **Three rounds are one observation.** At temperature 0 every cell has the same outcome in all
  three rounds, with the same or nearly the same trace.
- **The notes and tasks were written for this study** (`note_origin = researcher_authored`). The
  code changes are real upstream commits. None of this is an observed incident of stale documentation.
- **The tasks were built so the stale claim matters.** That is the purpose of the track, and it means
  the cases show that the effect exists, not how often it occurs.
- **The gain comes from the experimental claim checker.** The released DocAgent helper only reports
  that the covered file changed (true for all three cases).
- **S02 is graded by matching the answer string.** S01 and S03 are graded by an executable oracle;
  S03's oracle also requires that the package still has one implementation.
- **One small model on one PC.** The original four cases ran on a different machine; model, settings
  and limits match, hardware and Ollama patch version do not.
- **S01's original gate record is an error.** The case tool's gate step failed on Windows line
  endings during the runs. It did not affect any packet or session. The supplemental re-check with
  the fixed tool is stored separately in `results/source_audit/` and does not replace the original.
- **No memory measurements.**

## Checks made before and after the sessions

- `cases.py validate`: all three claims are supported at s and contradicted at t.
- `source/oracle_check.json`: each patch oracle fails on the clean tree at t, passes with a reference
  edit, and fails with the stale edit (S01: the removed keyword; S03: a redefinition in `wsgi.py`).
- All nine blind/checked pairs started from identical note bytes; all nine source-only sessions
  received no note.
- Offline replay of the three round-1 reports is byte-identical to the saved reports, with no model call.

## Layout

```
source/cases.json, cases.evaluator.json   manifest and evaluator-only answer (same schema as C01-C04)
source/CASE_EVIDENCE.md                   commits, source lines and the reason for each task
source/verify_oracles.py, oracle_check.json   oracle sanity check with reference and stale edits
source/run_rounds.py, audit.py            the round runner and the supplemental audit
results/round_01..03/<case>/              case.json and attempts (summary, ledger, events, packets, patch)
results/round_01..03/reports/             case reports and index from the upstream driver
results/stability/                        sessions.csv, trios.csv, stability.md, stability.json
results/source_audit/audit_summary.json   gate re-check, replay comparison, per-arm measures
results/configs/, results/logs/           backend configs per seed and command logs
```

## Reproduce

Driver: `xiangruiSun/DocAgent` at `24587f7` (the first revision with the source-only arm), with
`experiments/case_studies/cases.py` and `experiments/backends/toolloop_agent.py` unchanged.

```bash
python source/verify_oracles.py --driver <DocAgent>/experiments/case_studies/cases.py --cache .cache
python source/run_rounds.py --driver <DocAgent>/experiments/case_studies/cases.py --cache .cache --out results
python source/audit.py --driver <DocAgent>/experiments/case_studies/cases.py --cache .cache --results results
```

`run_rounds.py` refuses to overwrite an existing round. Offline, for one report:

```bash
python <DocAgent>/experiments/case_studies/cases.py replay --case S01 --runs results/round_01 --offline --out /tmp/replayed
```
