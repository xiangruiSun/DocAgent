# Full SWE-bench Lite study

The full study runs all 300 SWE-bench Lite test issues in three arms (source only, static stale
documentation, selective checking), split into two halves of 150 issues. How to run a half and how
to combine them is in `docs/full_run_guideline.md`.

| Folder | What it is | Status |
|---|---|---|
| `part-1/` | Shard 1/2: 150 issues. `summary.md` is the report, `per_issue.csv` has one row per issue and arm, `report.json` has everything the report was built from. | Graded |
| `part-2/` | Shard 2/2: the other 150 issues, with the same three files and an `evidence/` folder. | Graded. The folder is added by its own pull request. |
| `combined/` | The two halves together, built with `bench.py combine`: `summary.md`, `per_issue.csv`, `report.json`. | Built from both graded halves |

## Combined

- **Counted issues:** 293 of 300 passed their controls. The seven excluded are the four listed
  under Part 1 plus `psf__requests-863`, `psf__requests-1963` and `pytest-dev__pytest-7168` from
  Part 2. `sympy__sympy-18057` passed its controls but was not graded in any arm, so 292 issues
  have a grade in all three arms.

| Arm | Resolved | Rate of 292 graded | Patch but unresolved | No patch | Input tokens |
|---|---:|---:|---:|---:|---:|
| Source only | 79 | 27.1% | 121 | 92 | 31,843,123 |
| Static stale | 78 | 26.7% | 131 | 83 | 41,641,471 |
| Selective | 81 | 27.7% | 124 | 87 | 42,393,682 |

`combined/summary.md` divides by the 293 counted issues and so prints 27.0%, 26.6% and 27.6%.

Static against selective, paired: both 68, neither 201, selective only 13, static only 10; exact
sign test on the 23 discordant pairs p = 0.68. In the 45 issues where the stale packet exposes a
named drift: 10 resolved by both, 33 by neither, 2 by selective only, none by static only.

### What to keep in mind when reading it

- **No measurable difference between the arms.** The selective arm made 679 claim checks; 18
  claims were contradicted, 14 of them repaired and 4 omitted. None of the 23 discordant pairs
  involves a claim the check changed.
- **`summary.md` says the parts are not comparable, and the one failed check is a false alarm.**
  The check compares the SHA-256 of the released helper `skills/docagent/scripts/docagent.py`.
  Part 1 hashed a Windows checkout with CRLF line endings (`a612294a…`), Part 2 hashed the file
  with LF line endings (`8524ac4a…`), which is also the hash of the committed file. With the line
  endings normalised the Part 1 file has the same hash. Both halves ran `main` at `6c12f36`, and
  every other check passes.
- **The retry rule was applied in Part 1 only.** Part 1 retried its nine errored sessions once.
  Part 2 has one errored session, `sympy__sympy-13647` in the source-only arm, which was not
  retried. It is not part of a static/selective pair.
- **Relevance annotation is still missing**, as in Part 1, and there is still one session per
  cell.

The figures drawn from this report, and the tables they were drawn from, are in
`docs/figures/full_run/`.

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
