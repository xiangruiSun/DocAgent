# Adaptive policy: offline comparison and A/B test

This package holds the results for the adaptive policy (`adaptive_stale`), which replaces the fixed
check of three claims with two steps: every stored claim is verified against the current source
before the session, and the claims that changed are ranked by a learned utility so that a short
digest of the highest-ranked changes is placed at the front of the context. The context keeps the
8,000-byte cap of the stale packet. The code is in `experiments/paired_runs/prlib/adaptive.py` and
the driver is `experiments/paired_runs/adaptive_ab.py`.

The report names the conditions differently from the data files: the stale packet
(`static_stale`) is "unverified memory", the fixed check (`selective_stale`) is "DocAgent, fixed
policy", and the adaptive context (`adaptive_stale`) is "DocAgent, full method".

## Offline comparison (no model call)

Run on the 146 counted issues of shard 1/2 of the full study (`../full_run/part-1/`).

| What reaches the agent | Stale packet | Fixed check (k = 3) | Adaptive |
|---|---:|---:|---:|
| False claims shown | 139 (27 issues) | 131 (25 issues) | 0 |
| Changed claims corrected or withheld | 0 | 8 | 1,156 |
| Issues where a change in a fix file is surfaced (of 19) | 0 | 4 | 16 |

Verifying a memory of about 8,700 claims takes 2.9 s per issue and the features 0.6 s. The digest
holds 1,089 lines over the 146 issues, 39 of them about a file the fix edits, and it displaces
1,538 routed claims to stay under the byte cap. The mean context grows from 6,616 to 7,734 bytes.

## A/B test

- **Issues:** 19, chosen by one rule fixed before any session: a counted issue of shard 1/2 with
  at least one claim that no longer holds at the task revision in a file the reference patch
  edits. The rule reads the names of the files in the reference patch on the evaluator side only;
  neither arm sees them.
- **Arms:** the stale packet (`static_stale`) against the adaptive context (`adaptive_stale`), in
  random order per issue, with fresh sessions for both arms on 2026-12-06.
- **Budgets:** 30 actions (the benchmark budget) and 12 actions; 900 s per session.
- **Model:** `qwen3-coder:30b` on Ollama 0.40.21, temperature 0; embeddings from `bge-m3`.
- **Weights:** for each issue the utility is fitted on the other 149 issues of the half, so no
  issue contributes a label to its own context.
- **Grading:** the official SWE-bench harness (5.0.1) through the repository's grading workflow.

| | Budget 30 (19 pairs) | | Budget 12 (18 pairs) | |
|---|---:|---:|---:|---:|
| | Stale | Adaptive | Stale | Adaptive |
| Resolved | 3 | 3 | 4 | 2 |
| Resolved by this arm only | 1 | 1 | 2 | 0 |
| Exact sign test | p = 1.00 | | p = 0.50 | |
| Patch edits a fix file | 14 | 15 | 8 | 6 |
| No patch | 4 | 3 | 10 | 11 |
| Stopped at the action limit | 1 | 0 | 7 | 10 |
| Mean actions | 17.3 | 17.5 | 11.2 | 10.7 |
| Mean input tokens | 167k | 178k | 94k | 90k |

At budget 30 the discordant issues are `pydata__xarray-3364` (stale only) and
`pytest-dev__pytest-5495` (adaptive only). At budget 12 they are `sympy__sympy-16988` and
`pytest-dev__pytest-5495`, both resolved with the stale packet only.

## What to keep in mind when reading it

- **The A/B test shows no benefit.** The adaptive context is sound and surfaces the relevant
  change far more often, but it resolves no more issues than the stale packet, and nominally fewer
  at the tight budget. Nineteen issues cannot establish a difference in either direction.
- **One pair is excluded at budget 12.** The stale-packet session of
  `matplotlib__matplotlib-26011` ended in a server error twice (one retry, as in the full study),
  so the paired counts at budget 12 cover 18 issues. `ab_summary.json` counts sessions per arm over
  all 19 issues, which is why it lists 12 sessions without a patch and 11 at the action limit for
  the adaptive arm; the table above counts the 18 pairs.
- **The issues are selected with evaluator-side information.** The sample is the stratum where a
  stale claim is most likely to matter, not a random sample of the benchmark.
- **One session per cell and one local model.**
- **The fixed check was not rerun.** The A/B test compares the adaptive context with the stale
  packet only; the fixed check appears in the offline comparison.

## Files

| File | Content |
|---|---|
| `offline_summary.json` | Totals of the offline comparison. |
| `offline_per_issue.csv` | One row per issue: claims, changed claims, what each policy shows, timings and context size. |
| `selection.json` | The selection rule and the 19 issues, with the number of changed claims in fix files. File names from the reference patch are left out. |
| `weights.json` | The fitted weights for each held-out issue and their mean. |
| `ab_summary.json` | Per budget and arm: resolved, Wilson interval, patches, actions, tokens, and the paired counts. |
| `ab_per_issue.csv` | One row per budget and issue with the outcome of both arms. |

The per-session folders (event logs and patches) are not in this package because their records
contain machine-specific paths; they are with the person who ran the test.
