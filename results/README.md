# Experiment results

Result packages from the DocAgent staleness experiments, as handed in. The code that produced them
is under `experiments/`; the requirements are under `docs/requirements/`.

| Folder | What it is | Status |
|---|---|---|
| `task1/` | Task 1: four staleness case studies (C01 to C04) on `qwen3:8b`, three rounds, blind and checked arms, with source audit. Start at `README_FOR_XIANGRUI.md`. | Second-human review pending. No source-only arm. |
| `task1_stale_info/` | Task 1 stale-information track: three repair cases (S01 to S03) on `qwen3:8b`, three rounds, source-only, blind and checked arms. Start at `README.md`. | Second-human review pending. |
| `task2/` | Task 2: one pilot and four held-out SWE-bench Lite issues on `qwen3-coder:30b`, three arms, 15 live sessions. Start at `READ_FIRST_UNGRADED.txt`. | Solver sessions only, as handed in before grading. The grades are in `task2_graded/`. |
| `task2_graded/` | Task 2 completed: official SWE-bench controls and grades for the 15 sessions, relevance annotations and the rebuilt report. Start at `README.md`. | Graded. All controls passed; paired static/selective difference is 0 on four held-out issues. Relevance annotation awaits human review. |
| `full_run/` | Full SWE-bench Lite study, 300 issues in two halves on `qwen3-coder:30b`, three arms, 30-action budget. `part-1/` and `part-2/` hold the graded reports for the two halves, `combined/` the report for all 300. Start at `README.md`. | Both halves graded: 292 issues graded in all arms; resolved 79 source-only, 78 static stale, 81 selective; static against selective p = 0.68. |
| `task1_generalization/` | Task 1 on other models: the seven original cases on seven hosted models, seven cross-file cases (P01 to P07) on six models, and an action-budget sweep on the cross-file cases with four models (`budget_sweep/`). Start at `README.md`. | The 6/21 against 17/21 gap of `qwen3:8b` does not reappear on any other model at 8 actions. With 1 to 4 actions the stale note hurts (37 passes against 66 with no note); a check charged to the budget is worse (19), a free check restores 66. No second review yet. |
| `task2_reviewed_subset/` | Task 2 pipeline on 13 counted hand-reviewed SWE-bench Lite issues at a 180-day gap, with `qwen4-max` once and `deepseek-v4.1-flash` under three seeds. Start at `README.md`. | Graded locally with the official harness. No stable difference between arms; differences of two issues do not repeat across seeds. Not to be pooled with `full_run/`. |
| `task1_source_only/` | Task 1 no-note control for C01 to C04 on `qwen3:8b`, three rounds, run later on a local workstation. Start at `README.md`. | 9 of 12 sessions pass (C01 0/3, C02 to C04 3/3). With S01 to S03 the no-note arm passes 12 of 21. Not from the same machine or batch as the arms it is compared with. |
| `task1_four_arm/` | Task 1 again in one batch: the seven cases (C01 to C04, S01 to S03) on `qwen3:8b`, three rounds, in four arms: no note, stale note, fixed check, and the adaptive policy (the claim is verified before the session at no cost in actions, and what changed leads the note). Start at `README.md`. | 84 sessions completed. Passes of 21: 12 with no note, 6 with the stale note, 16 with the fixed check, 18 with the adaptive policy. The two checked arms differ in one case (C01). The report's case figure uses this batch. |
| `adaptive_ab/` | Adaptive policy (verify every claim before the session, rank the changed claims by a learned utility): offline comparison on the 146 counted issues of shard 1/2, and an A/B test against the stale packet on 19 selected issues at 30 and 12 actions. Start at `README.md`. | Graded. Offline the adaptive context shows no false claim (139 with the stale packet). In the A/B test it resolves 3 against 3 of 19 at 30 actions and 2 against 4 of 18 at 12 actions (p = 0.50): no benefit shown. |
| `full_run_four_arm/` | SWE-bench Lite with the adaptive arm on the 293 counted issues of `full_run/`: all four arms in one batch on a hosted `qwen3-coder` 30B backend (OpenRouter, tool calls in the model's text format), and the adaptive arm alone on the Ollama backend of `full_run/`. Start at `README.md`. | Graded locally with the official harness. Hosted: resolved 81 source-only, 84 static stale, 81 selective, 85 adaptive of 293; adaptive against static stale 19 to 18, p = 1.00. Ollama: adaptive resolves 80 of the 292 issues graded in `full_run/` (79, 78, 81 there). No measurable difference between arms on either backend. |

The one-issue pipeline validation is separate, under `experiments/pilot_results/`. Figures for three
representative cases are under `docs/figures/`.

## How these files are stored

- **Bytes are kept as handed in.** `.gitattributes` turns off line-ending conversion for this folder,
  so the checksum files inside the packages still verify (`sha256sum -c SHA256SUMS.txt` in `task1/`
  and `task1_stale_info/`).
- **Large files use Git LFS.** The 38 `task2/prepared/*/claim_index.json` files (about 130 MB in
  total) are LFS objects. Install Git LFS and run `git lfs pull` to fetch them; without it they
  appear as small pointer files. Nothing else in Task 2 needs them to be read.
- **`task1/` and `task2/` are unmodified copies** of the teammates' packages.
- **`task2_graded/official/` is the grader's output byte for byte**; `SOURCE.json` there records
  the checksum and source commit of every file.
- **`task1_stale_info/` has machine-specific values replaced** with `<package>`, `<repo>`,
  `<python>`, `<temp>`, `<home>` and `<host>`, and its checksum file was regenerated after that.
  The clone cache it was run from is not included.

## Reading across the packages

- All agent sessions used temperature 0. Rounds with different seeds gave the same outcome in almost
  every cell, so repeated rounds are close to one observation each.
- Every stored note in the Task 1 packages was written for the study. The code changes are real
  upstream commits.
- Task 1 gains come from the experimental claim checker. The released DocAgent helper contributes
  only its file-level change signal.
- `task1/` was run at DocAgent `d44ab1b`; replaying its reports with a later `cases.py` adds one
  line per report (the per-arm result line introduced with the source-only arm).
