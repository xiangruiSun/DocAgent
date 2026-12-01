# Task 2: official SWE-bench grades

This folder completes the Task 2 package in `../task2/`. That package holds the 15 live solver
sessions (one pilot issue and four held-out issues, three arms each, `qwen3-coder:30b`) but was
handed in before grading: the evaluator controls had not been run, no patch had been sent to the
official SWE-bench harness, and the relevance annotations were empty. Those three steps were done
on 2026-11-30 and their output is here. Nothing in `../task2/` was changed, and no solver session
was rerun.

## Outcome

Every evaluator control passed, so all five issues are gradeable. On the four held-out issues the
three arms resolved the same single issue. The paired comparison between the stale packet used as
written (`static_stale`) and the stale packet with the claim check (`selective_stale`) is: both
resolved 1, neither resolved 3, selective only 0, static only 0. The paired difference is 0.

| Issue | Role | Base control | Reference patch | source_only | static_stale | selective_stale |
|---|---|---|---|---|---|---|
| pytest-dev__pytest-11143 | pilot | fails as required | resolved | resolved | resolved | resolved |
| sympy__sympy-12454 | held-out | fails as required | resolved | unresolved | unresolved | unresolved |
| pytest-dev__pytest-7373 | held-out | fails as required | resolved | resolved | resolved | resolved |
| pytest-dev__pytest-7432 | held-out | fails as required | resolved | no patch | unresolved | unresolved |
| sphinx-doc__sphinx-8801 | held-out | fails as required | resolved | no patch | no patch | no patch |

"Fails as required" means the unmodified base commit left at least one FAIL_TO_PASS test failing
and was graded unresolved. "No patch" means the session ended with an empty diff; the official
harness does not run tests for an empty prediction, and the report counts it as unresolved. The
pilot issue is a development run and is not part of the paired count.

### What the tests show for the unresolved patches

The official reports list every FAIL_TO_PASS (F2P) and PASS_TO_PASS (P2P) test.

| Issue | Arm | F2P passing | P2P failing | What the patch did |
|---|---|---|---|---|
| sympy-12454 | source_only | 1 of 2 | 0 of 134 | Bounded the column loop in `is_upper` with `min(i, self.cols)`. `test_hessenberg` still fails. |
| sympy-12454 | static_stale | 1 of 2 | 0 of 134 | Byte-identical to the source-only patch. |
| sympy-12454 | selective_stale | 0 of 2 | 4 of 134 | Used `range(i, self.cols)`, which changes what `is_upper` tests. Breaks `test_LUdecomp`, `test_QR`, `test_QR_non_square` and `test_upper_triangular_solve`. |
| pytest-7432 | static_stale | 0 of 1 | 0 of 77 | Added a `runxfail` condition that leaves the reported behaviour unchanged. |
| pytest-7432 | selective_stale | 1 of 1 | 1 of 77 | Removed the `runxfail` branch. The target test passes and `test_xfail_run_anyway` breaks. |

So the two memory arms did not always write the same patch, but neither difference reached a
resolved grade, and on sympy-12454 the selective arm's patch was the worse one. Each cell is one
session at temperature 0 with one seed, so these differences cannot be attributed to the claim
check.

### Cost and exploration

| Held-out issue | Input tokens: source / static / selective | Reads before the first relevant file: source / static / selective |
|---|---|---|
| sympy-12454 | 21,346 / 39,551 / 42,400 | 1 / 1 / 1 |
| pytest-7373 | 37,233 / 33,132 / 36,996 | 8 / 2 / 1 |
| pytest-7432 | 59,257 / 46,350 / 52,134 | 2 / 1 / 1 |
| sphinx-8801 | 50,701 / 100,952 / 97,121 | 7 / 2 / 2 |
| Total | 168,537 / 219,985 / 228,651 | |

Both memory arms reached a relevant source file sooner than the source-only arm on two issues, and
used more input tokens in total, mostly on sphinx-8801. "Relevant" follows `relevance.json` (see
below), which is provisional.

### What the claim check did

The selective arm was limited to three checks per session while 47 to 73 exposed claims were
suspect. It made four repairs across the held-out issues (one in pytest-7373, three in
pytest-7432). All four only added type annotations to a signature, for example
`MarkEvaluator.__init__(self, item, name)` became `MarkEvaluator.__init__(self, item: Item, name: str)`,
so the stale text had not misstated how the function is called. Of the three contradicted claims
annotated as task-relevant, one was repaired (K00740, pytest-7373), one was exposed but not among
the three checks (K01163, pytest-7432), and one was never routed to the solver (K01671,
sphinx-8801). No supported claim was rejected. The three checks went to the first suspect claims
in packet order, not to the claims closest to the issue: in the pilot all three were spent on
claims that were still correct, and in sympy-12454 two of the three were.

## What this does and does not support

- The pipeline works end to end on real issues: preparation, three matched arms, official controls
  and official grading, all recorded.
- These four issues give no evidence that the claim check changes the resolve rate, in either
  direction. Four pairs with zero discordant outcomes cannot separate the arms.
- The stale packets in this study carried little task-relevant drift, so the check had almost
  nothing consequential to correct. The Task 1 case studies remain the evidence for what the check
  does when a stale claim matters.

## Deviations and limits to report

1. **Controls ran after the solver.** The requirements ask for the evaluator controls before any
   solver session. Here the solver sessions were recorded first and the controls were run during
   grading. All five controls passed, so no session has to be discarded, but the order differs
   from the protocol. Within each grading run the patches were also graded before the controls.
2. **Relevance annotation is provisional.** `relevance.json` was written by an AI assistant in one
   pass from the issue text and the pre-fix source. The reference patch, the test patch and the
   official test output were not opened for it. It has not been reviewed by a human, and a language
   model may have seen these public issues during training.
3. **One session per cell.** One seed, temperature 0, four held-out issues.
4. **Three checks per session** against 47 to 73 suspect claims, so most suspect claims reached
   the solver unchecked in the selective arm.
5. **sphinx-8801 has a 243-day gap** between the memory revision and the task revision, against
   30 to 32 days for the other issues, and all three of its sessions hit the 12-action limit with
   no patch.
6. **Not measured:** a full rebuild of memory from current source, the released review-and-sync
   workflow, fresh-memory arms, and rebuild amortisation.

## Files

| Path | Content |
|---|---|
| `official/<issue>-controls/` | `base_control/` and `gold_control/`: the harness `report.json`, test output and outcome for the unmodified base and for the reference patch. |
| `official/<issue>-attempts/` | One folder per solver attempt: harness `report.json`, `test_output.txt`, `run_instance.log`, `outcome.json`. Empty predictions have `outcome.json` only. |
| `official/*/done.json` | Grader environment: harness version, dataset revision, image digest, GitHub run id, timings. |
| `official/SOURCE.json` | For every imported file, its SHA-256 and the grading branch and commit it was copied from. |
| `relevance.json` | Task-relevant paths and claim ids per issue, with the rule used and the basis for each. |
| `report/` | `summary.md`, `per_issue.csv` and `report.json`, rebuilt offline from `../task2/` and `official/`. |

The reference patch, the evaluation script and the reference run log are not stored anywhere in
this repository; the grader keeps them on its side and returns only reports and test output.

## How it was graded

The teammate's ten grading requests (`../task2/grading_requests/`, one controls request and one
attempts request per issue) were published unchanged, one branch per issue. Before publishing,
every prediction was compared with the `patch.diff` recorded for its attempt; all matched. The
`SWE-bench official grading` workflow ran `experiments/grader/remote_grade.py` on GitHub-hosted
runners with Docker.

- Harness: `swebench` 5.0.1 at `87ab1f6ced28f75ba73ca899dc759b019310944a`.
- Dataset: `SWE-bench/SWE-bench_Lite`, test split, revision `b0dde1093fe417d83b7184254edf8199c1f0dff5`.
- Manifest hash: `e958c27c1a0a3dd1e6f6b385f8b8c7e4f622e293f32f2b38297ffb11353f0530`, unchanged.
- Base control: harness `run_instances(skip_patch=True)`. Reference control: `predictions_path="gold"`.

| Issue | GitHub Actions run | Evaluation image digest (sha256) |
|---|---|---|
| pytest-dev__pytest-11143 | 46546270131 | `e08ce142adec…` |
| sympy__sympy-12454 | 46546276659 | `2eea525d4f7b…` |
| pytest-dev__pytest-7373 | 46546284150 | `f54aca361060…` |
| pytest-dev__pytest-7432 | 46546290795 | `5ec7065f9477…` |
| sphinx-doc__sphinx-8801 | 46546298936 | `713ff4129c27…` |

Full digests are in each `done.json`.

## Rebuild the report

From the repository root (the Git LFS files are not needed for this):

```
python experiments/paired_runs/bench.py report \
  --manifest results/task2/prepared/frozen.json \
  --results results/task2_graded/official \
  --relevance results/task2_graded/relevance.json \
  --out results/task2_graded/report
```

The command reads saved files only and makes no model call. Only `generated_at` changes between
runs.
