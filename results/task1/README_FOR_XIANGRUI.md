# Task 1 handoff for Xiangrui

**Submit this whole `Task1_Submission/` directory (or `DocAgent_Task1_For_Xiangrui.zip`)** together with the source Git branch link. The four required Task 1 cases have been run and their source evidence audited. **The required independent second-human reviewer sign-off remains pending**; see `REVIEWER_FORM_PENDING.md`.

## Read first

1. `REVIEW_REPORT_EN.md` — concise case-by-case interpretation, limitations, and acceptance status.
2. `results/main/reports/index.md` — four case reports from the first of three matched rounds.
3. `results/main/C01..C04/` — initial case data and **eight real-model agent sessions** (each has `summary.json`, `ledger.jsonl`, `agent.events.jsonl`, `patch.diff`, note packets, etc.).
4. `results/source_audit/` — actual s/t API behavior for C02, pytest collection commands/exits/node IDs for C03, extra Gate check and byte-identical offline replay for C01–C04.
5. `results/stability/stability.md` — three matched rounds (24 sessions). Round-2/3 raw traces live in `results/repeat_runs/`.
6. Optional archives: `appendix_original_8_sessions.zip` (first pre-repeat batch, including host/software logs) and `appendix_C02_C04_six_rounds.zip` (24 extra targeted repetitions).

## Code provenance

- Original Task 1 case runner, backend and fake smoke test: [xiangruiSun/DocAgent](https://github.com/xiangruiSun/DocAgent), pinned SHA `d44ab1bb365fb7c151577dbd321a52fbf06d38ae`, in `experiments/case_studies/` and `experiments/backends/`.
- Owner's RunPod wrapper and manifest: [ZijianZhang22/Graphreasoning_agent · docagent_task1_runpod](https://github.com/ZijianZhang22/Graphreasoning_agent/tree/feature/docagent-task1-runpod-qwen3-8b/docagent_task1_runpod), branch `feature/docagent-task1-runpod-qwen3-8b`.
- `source/docagent_task1_runpod/` here contains the reproducibility inputs and scripts captured with the experiment. It is a **wrapper and case dataset**, not a replacement for the upstream `cases.py`.
- Primary cases' Git changes are all natural commits, while *memory notes are researcher authored*.

## Quick offline replay (after cloning pinned DocAgent)

```bash
python DocAgent/experiments/case_studies/cases.py replay \
  --case C03 --runs Task1_Submission/results/main --offline \
  --out /tmp/task1-offline-reports
```

Use `--case C01`, `C02`, `C03`, `C04` separately. The four already-replayed Markdown files are also stored at `results/source_audit/replayed/` and match the saved first-round reports byte for byte. This does not contact a model.

## Source verification and live rerun

On a fresh RunPod (the original wrapper expects `/workspace/`), clone the owner branch, then run from `docagent_task1_runpod/`:

```bash
bash launch.sh setup
bash launch.sh smoke
bash launch.sh validate "$PWD/cases.json"
python3 verify_case_evidence.py --cache /workspace/docagent-task1/cache
bash run_all.sh
```

These commands require a real Ollama/Qwen3:8B setup and may re-download source/model files. The `README.md` under `source/docagent_task1_runpod/` has more details. Do not include fake smoke observations in experimental results.

## Why this package is structured this way

Xiangrui's brief calls for a package at DocAgent `experiments/case_studies/`, four evidence-backed reports, eight primary agent sessions, a source/evidence bundle, independent local oracles, compact tool traces, and offline replays. We keep the original upstream driver at its source location and include the owner's case manifest and inputs here; the artifact package is a separate review-oriented handoff folder. The extra repetitions are supplements, not a changed Task 1 definition. **A second person's independent source-label review is still required before marking the Task 1 acceptance fully signed off.**
