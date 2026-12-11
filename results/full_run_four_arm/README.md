# SWE-bench Lite with the adaptive arm: one four-arm run on a hosted backend, and the adaptive arm on Ollama

`../full_run/` has three arms on the 293 counted issues of SWE-bench Lite. The adaptive policy
(`adaptive_stale`, "DocAgent, full method" in the report) had only been run on the 19 issues of
`../adaptive_ab/`. This package adds it on all 293 counted issues, in two runs:

| Run | Backend | Arms | Sessions |
|---|---|---|---|
| Hosted | `qwen/qwen3-coder-30b-a3b-instruct` on OpenRouter, provider pinned to Amazon Bedrock | all four, in one batch | 1,172 |
| Ollama | `qwen3-coder:30b` on Ollama 0.40.21 (Q4_K_M), the backend of `../full_run/` | `adaptive_stale` only | 293 |

Both runs use the 293 counted issues of `../full_run/` (listed in `counted_issues.txt`) with
re-prepared manifests (see the end of this file), 30 actions and 900 seconds per session, temperature 0, seed 20261119, one
session per issue and arm. Sessions ran on 2026-12-10 and 2026-12-11 (UTC).

The condition names in the report: `source_only` is "no memory", `static_stale` is "unverified
memory", `selective_stale` is "DocAgent, fixed policy", `adaptive_stale` is "DocAgent, full method".

## Hosted run, four arms

| Arm | Resolved | Rate of 293 (Wilson 95%) | Patch but unresolved | No patch | Mean actions | Input tokens |
|---|---:|---:|---:|---:|---:|---:|
| Source only | 81 | 27.6% (22.8 to 33.0) | 149 | 63 | 15.0 | 29,896,819 |
| Static stale | 84 | 28.7% (23.8 to 34.1) | 159 | 50 | 14.1 | 37,086,112 |
| Selective | 81 | 27.6% (22.8 to 33.0) | 156 | 56 | 16.4 | 37,735,181 |
| Adaptive | 85 | 29.0% (24.1 to 34.5) | 140 | 68 | 14.4 | 39,008,326 |

The selective arm spends 2.32 of its actions per session on claim checks (679 checks on 227
issues; 661 claims supported, 18 contradicted). The adaptive arm verifies before the session and
spends none.

Paired, on 293 issues (exact two-sided sign test on the discordant pairs):

| Comparison | First only | Second only | Difference in points (95%) | p |
|---|---:|---:|---:|---:|
| Adaptive against static stale | 19 | 18 | +0.3 (-3.7 to +4.4) | 1.00 |
| Selective against static stale | 15 | 18 | -1.0 (-4.9 to +2.8) | 0.73 |
| Adaptive against selective | 19 | 15 | +1.4 (-2.5 to +5.3) | 0.61 |
| Adaptive against source only | 20 | 16 | +1.4 (-2.6 to +5.4) | 0.62 |
| Static stale against source only | 20 | 17 | +1.0 (-3.0 to +5.1) | 0.74 |
| Selective against source only | 12 | 12 | 0.0 (-3.3 to +3.3) | 1.00 |

**No measurable difference between any two arms.**

## Ollama run, adaptive arm

On the 293 counted issues the adaptive arm resolves 81, leaves 135 patches unresolved and writes
no patch in 77 sessions (mean 15.0 actions, 42,733,217 input tokens). `sympy__sympy-18057`, which
has no grade in `../full_run/`, is graded and resolved here; on the 292 issues graded in
`../full_run/` the adaptive arm resolves **80**, next to 79 source only, 78 static stale and
81 selective there.

Paired against the three arms of `../full_run/combined/` on those 292 issues:

| Adaptive against | Adaptive only | Other only | Difference in points (95%) | p |
|---|---:|---:|---:|---:|
| Static stale | 14 | 12 | +0.7 (-2.7 to +4.1) | 0.85 |
| Selective | 12 | 13 | -0.3 (-3.7 to +3.0) | 1.00 |
| Source only | 20 | 19 | +0.3 (-3.8 to +4.5) | 1.00 |

## The two backends side by side

Same arm, same 293 issues, the two backends (Ollama numbers for the first three arms are from
`../full_run/combined/per_issue.csv`):

| Arm | Ollama | Hosted | Both | Ollama only | Hosted only |
|---|---:|---:|---:|---:|---:|
| Source only | 79 | 81 | 56 | 23 | 25 |
| Static stale | 78 | 84 | 62 | 16 | 22 |
| Selective | 81 | 81 | 70 | 11 | 11 |
| Adaptive | 81 | 85 | 61 | 20 | 24 |

The totals agree within six issues per arm. Which issues are resolved changes more than that: an
arm keeps 71% to 86% of its resolved issues when the backend changes. This is the same size as the
disagreement between two arms on one backend.

## What to keep in mind when reading it

- **The hosted run does not use the provider's tool-call field.** `toolloop_agent.py` with the
  `tools` parameter on this provider ended without a patch in about 85% of sessions (9 patches in
  a sample of 59 sessions): the provider converts tool calls to JSON, the model was trained on a
  plain-text call format, and edits then fail with "old_text was not found".
  `experiments/backends/toolloop_agent_nativetext.py` writes the tool definitions into the system
  prompt in the model's own format, sends no `tools` parameter, and parses the calls from the
  text. The same 59 sessions then gave 45 patches, and the full run 935 patches in 1,172 sessions
  (80%; `../full_run/` on Ollama: 69%). `toolloop_agent.py` is unchanged. A first hosted run made
  before this change (5 to 12 resolved per arm) is void and not included.
- **The Ollama adaptive arm is from another machine and another day than the three arms it sits
  next to.** Model build, Ollama version, settings and agent script are the ones of
  `../full_run/`; the machine was a rented one with four GPUs, one Ollama server per GPU and two
  parallel requests each, eight sessions at a time. Only the hosted run has all four arms from
  one batch.
- **Weights.** As in `../adaptive_ab/`: for each issue the utility is fitted on the other issues
  of its half (`adaptive_ab.py build-loo`), so no issue contributes a label to its own context.
  Embeddings are from `bge-m3` on Ollama in both runs.
- **`gold_files__test.json`.** `adaptive_ab.py` reads the names of the files in each reference
  patch from `experiments/.grader_store/datasets/`. The file was rebuilt for this run from the
  diff headers of the pinned dataset. It is evaluator-side only; no arm sees it.
- **Retries.** Sessions that ended with an infrastructure error were retried once with
  `--retry-infra`: two in total (`django__django-12184` on Ollama, HTTP 500; the selective session
  of `scikit-learn__scikit-learn-25638` on the hosted backend, "File name too long"). Both retries
  ended without a patch. Grading requests that failed on infrastructure (registry rate limit,
  container-name collision between two graders) were regraded; none is left.
- **Grading.** Official SWE-bench harness 5.0.1, run locally through `prlib.grading.run_local`
  (`experiments/grader/remote_grade.py`) by `experiments/grader/gradeloop.py`, not through the
  GitHub workflow. A session without a patch is counted as not resolved without a harness run.
- **One session per cell**, as in `../full_run/`.

## Files

| File | What it is |
|---|---|
| `api_per_issue.csv` | Hosted run: one row per issue and arm (terminal state, grade, actions, checks, tokens, patch size). |
| `ollama_adaptive_per_issue.csv` | Ollama run: one row per issue, adaptive arm. |
| `summary.json` | The tables above, with the paired counts. |
| `summarize.py` | Builds the two CSV files and `summary.json` from the unpacked evidence. |
| `counted_issues.txt` | The 293 counted issues. |
| `evidence/solver_runs.tar.gz` | `nat/` (hosted) and `oll/` (Ollama): per session the summary, events, prompts, contexts and patch; the grading requests; `full/` has the frozen manifests of the two halves and the backend files as run. |
| `evidence/official_grading.tar.gz` | The harness output for every graded request. |

## How it was run

```bash
# per half k = 1, 2
python experiments/paired_runs/bench.py prepare --config experiments/paired_runs/study.full.json --out ROOT/sK --all --shard K/2
python experiments/paired_runs/adaptive_ab.py candidates --prepared ROOT/sK/prepared --backend backend.embed.json
python experiments/paired_runs/adaptive_ab.py build-loo --prepared ROOT/sK/prepared
# per issue
python experiments/paired_runs/bench.py run --manifest ROOT/sK/prepared/frozen.json --backend BACKEND --instance-id ID
python experiments/paired_runs/adaptive_ab.py run --manifest ROOT/sK/prepared/frozen.json --backend BACKEND --counted ids.txt
# grading
python experiments/grader/gradeloop.py ROOT TAG WORKERS source_only static_stale selective_stale adaptive_stale
```

`BACKEND` is `experiments/backends/backend.openrouter-nativetext.json` for the hosted run and
`backend.ollama-remote.json` for the Ollama run.

The two halves were prepared again for this run, at `main` `4c02ded6` (manifests `faae659913da…`
and `5a20234f34b7…`; `../full_run/` was prepared at `6c12f36` and has `601476958e62…` and
`d1346e651809…`). The issue lists of the halves have the same hashes (`21bea99694e9…`,
`9b645048f91b…`). For shard 2/2, where `../full_run/part-2/frozen.json` is available, every issue
entry is the same except for the preparation time and timing fields, including the packet hash,
the exposed claims and the snapshot hashes; the manifests differ only in the checkout commit and
the freeze time.
