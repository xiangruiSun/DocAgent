# Full SWE-bench Lite study

The full study runs all 300 SWE-bench Lite test issues in three arms (source only, static stale
documentation, selective checking), split into two halves of 150 issues. How to run a half and how
to combine them is in `docs/full_run_guideline.md`.

| Folder | What it is | Status |
|---|---|---|
| `part-1/` | Shard 1/2: 150 issues. `summary.md` is the report, `per_issue.csv` has one row per issue and arm, `report.json` has everything the report was built from. | Graded |
| `part-2/` | Shard 2/2: the other 150 issues. | Pending |
| `combined/` | The two halves together, built with `bench.py combine`. | Pending |

## Part 1

- **Settings:** `main` at `6c12f36`, model `qwen3-coder:30b` on local Ollama (temperature 0, seed
  20261119, context 32768), 30 actions and 900 seconds per session, one session per issue and arm.
- **Manifest:** `601476958e62ae278b1b2830208a9b9f61edc67c0ba914169aa5e34abc4d875c`.
- **Grading:** official SWE-bench harness 5.0.1 on GitHub Actions, for the controls and for every
  patch.
- **Counted issues:** 146 of 150. Four failed their controls and are excluded: for
  `psf__requests-2148`, `psf__requests-2317` and `psf__requests-2674` the reference patch is not
  resolved in the official environment; for `django__django-14672` no test loads on the unfixed
  code, so the base control has no failing test to show.

| Arm | Resolved | Rate | Patch but unresolved | No patch | Input tokens |
|---|---:|---:|---:|---:|---:|
| Source only | 39 | 26.7% | 64 | 43 | 16,619,823 |
| Static stale | 40 | 27.4% | 70 | 36 | 21,525,724 |
| Selective | 37 | 25.3% | 61 | 48 | 21,184,472 |

Static against selective, paired: both 35, neither 104, selective only 2, static only 5; exact
sign test on the 7 discordant pairs p = 0.45. In the 21 issues where the stale packet exposes a
named drift, the two arms agree on every issue (4 resolved by both, 17 by neither).

### What to keep in mind when reading it

- **This half shows no advantage for selective checking.** The selective arm made 331 claim checks,
  which led to 5 repairs in 3 issues. None of the 7 discordant pairs involves a repair.
- **Nine sessions ended on a malformed tool call.** The model wrote a tool call that Ollama could
  not parse and answered with HTTP 500; the pipeline records this as an infrastructure error. Each
  was retried once with `--retry-infra`: 8 completed, and `matplotlib__matplotlib-26011`
  (selective) still counts as an error. The retries change no discordant pair; without them the
  resolved counts would be 38, 39 and 36.
- **Relevance annotation is missing.** The counts of outdated claims that were exposed or
  corrected need a human annotation of each issue and are zero in the report for that reason.
- **One session per cell.** With temperature 0 and a fixed seed there is no estimate of
  run-to-run variation.

The solver sessions, traces and patches are not in this folder; they stay with the person who ran
the half (`experiments/out/full-1of2/`). The official grading output is on the `grading/s1of2-*`
branches of the repository.
