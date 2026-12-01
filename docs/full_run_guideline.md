# Full SWE-bench Lite run: guideline for the two of us

We run all 300 SWE-bench Lite test issues, three arms each, in two halves.

| | Part 1 | Part 2 |
|---|---|---|
| Who | repository owner | partner |
| Shard | `1/2` | `2/2` |
| Issues | 150 | 150 |
| Output folder | `experiments/out/full-1of2` | `experiments/out/full-2of2` |
| Merges the two reports at the end | yes | sends `report.json` to Part 1 |

This file is the checklist. The full explanation of every step, the compute options and the
troubleshooting table are in [experiments/paired_runs/FULL_RUN.md](../experiments/paired_runs/FULL_RUN.md).

## 1. Rules we both follow

1. **Same code.** Both work from the same commit of `main`. Write the commit hash in the table at
   the bottom before preparing. Do not pull new pipeline changes in the middle of a half.
2. **Same settings.** Use `experiments/paired_runs/study.full.json` exactly as committed. It fixes
   the dataset revision, the seed, 30 actions and 900 s per session, and 3 claim checks.
3. **Same model.** `qwen3-coder:30b` from Ollama on both sides, temperature 0, seed 20261119,
   context 32768. Where it runs (own GPU, rented GPU) does not matter; the model build does. Do not
   use a hosted API version on one side and Ollama on the other.
4. **One backend file per half.** Do not edit it after the first real session.
5. **Controls before solver.** Step 4 below must be graded before step 5 starts.
6. **Never edit a patch, never rerun a session that produced a result.** The only rerun allowed is
   `--retry-infra` after the model endpoint was down.
7. **No keys, addresses or machine paths in Git.** The backend copy lives in `experiments/out/`,
   which Git ignores.

The budget was raised from 12 actions and 360 s after the trial and the five-issue run: half of
those 24 sessions used all 12 actions and 9 ended with no patch. The context was raised from 16384
to 32768 with it, because a 30-action conversation does not fit in 16384 tokens. Results from the
five-issue run were made under the old budget and are not comparable with this study.

## 2. One-time setup (each person)

```
git clone https://github.com/xiangruiSun/DocAgent.git
cd DocAgent
ollama pull qwen3-coder:30b
```

- Python 3.10 or newer and Git. No Python packages are needed. On Windows, if `python` opens the
  Microsoft Store, type `py` wherever this file says `python`.
- Part 2 needs write access to the repository (collaborator), because grading pushes branches named
  `grading/...`.
- Copy the backend preset that fits your machine to `experiments/out/backend.json`:

| Where the model runs | Copy this file |
|---|---|
| GPU in your own machine (24 GB of VRAM) | `experiments/backends/backend.ollama-local.json` |
| Rented or remote GPU machine | `experiments/backends/backend.ollama-remote.json`, then set its address; or open an SSH tunnel and use the local file |

Then check the machine. Every line must say `ok` or `info`:

```
python experiments/paired_runs/bench.py doctor --config experiments/paired_runs/study.full.json --backend experiments/out/backend.json --live
```

## 3. Trial on three issues (each person, about half an hour)

Do this once before the real half. It is the first time batch grading runs on GitHub Actions, so
it also tests the pipeline itself. If anything fails here, stop and tell the other person.

Part 1:

```
python experiments/paired_runs/bench.py prepare --config experiments/paired_runs/study.full.json --out experiments/out/trial-1of2/prepared --all --shard 1/2 --limit 3
python experiments/paired_runs/bench.py grade --manifest experiments/out/trial-1of2/prepared/frozen.json --batch --controls --push --wait-s 1800
python experiments/paired_runs/bench.py run --manifest experiments/out/trial-1of2/prepared/frozen.json --backend experiments/out/backend.json --batch --require-controls
python experiments/paired_runs/bench.py grade --manifest experiments/out/trial-1of2/prepared/frozen.json --batch --push --wait-s 1800
python experiments/paired_runs/bench.py report --manifest experiments/out/trial-1of2/prepared/frozen.json --out experiments/out/trial-1of2/report
```

Part 2: the same five commands with `trial-2of2` in place of `trial-1of2` and `--shard 2/2` in
place of `--shard 1/2`.

The trial passed when `report/summary.md` lists three issues with controls `ok` and an outcome in
every arm. Trial sessions are not part of the study.

## 4. The real half

Run these in order. Each can be stopped and started again; finished work is never repeated.

### Part 1

```
python experiments/paired_runs/bench.py prepare --config experiments/paired_runs/study.full.json --out experiments/out/full-1of2/prepared --all --shard 1/2
python experiments/paired_runs/bench.py grade --manifest experiments/out/full-1of2/prepared/frozen.json --batch --controls --push
python experiments/paired_runs/bench.py run --manifest experiments/out/full-1of2/prepared/frozen.json --backend experiments/out/backend.json --batch --require-controls
python experiments/paired_runs/bench.py grade --manifest experiments/out/full-1of2/prepared/frozen.json --batch --push
python experiments/paired_runs/bench.py report --manifest experiments/out/full-1of2/prepared/frozen.json --out experiments/out/full-1of2/report
```

### Part 2

```
python experiments/paired_runs/bench.py prepare --config experiments/paired_runs/study.full.json --out experiments/out/full-2of2/prepared --all --shard 2/2
python experiments/paired_runs/bench.py grade --manifest experiments/out/full-2of2/prepared/frozen.json --batch --controls --push
python experiments/paired_runs/bench.py run --manifest experiments/out/full-2of2/prepared/frozen.json --backend experiments/out/backend.json --batch --require-controls
python experiments/paired_runs/bench.py grade --manifest experiments/out/full-2of2/prepared/frozen.json --batch --push
python experiments/paired_runs/bench.py report --manifest experiments/out/full-2of2/prepared/frozen.json --out experiments/out/full-2of2/report
```

### What each command does and when it is done

| # | Command | What it does | Done when |
|---|---|---|---|
| 1 | `prepare` | Clones the repositories, builds the memory and the stale packet for each issue. No model. | It prints `frozen` and your manifest hash. |
| 2 | `grade --controls` | Checks on the official harness that each issue fails before the fix and passes with the reference patch. | Rerun the same command until `graded` equals `issues`. |
| 3 | `run` | Three sessions per issue with the model. | The last line shows no session left to run. Rerun to resume. |
| 4 | `grade` | Sends the three patches of each issue to the official harness. | Rerun until `graded` equals `issues`. |
| 5 | `report` | Builds `summary.md`, `per_issue.csv` and `report.json` from saved files. | The files exist. |

Useful options:

- `run ... --limit 25` runs the next 25 issues that still need a session, then stops.
- `run ... --retry-infra` after the model endpoint was down. Only sessions without a solver result
  are run again.
- `grade ... --wait-s 1800` waits up to 30 minutes for the runners instead of returning at once.
- Step 4 can be run while step 3 is still going; it sends what is ready.

### Check after `prepare`

The last lines of `prepare` print the two halves. Both of us must see exactly this:

| Shard | Issues | Start of the ids hash |
|---|---|---|
| `1/2` | 150 | `21bea99694e9` |
| `2/2` | 150 | `9b645048f91b` |

If your output differs, you are on another commit or another dataset revision. Stop and compare.

What is in each half:

| Repository | Part 1 | Part 2 |
|---|---:|---:|
| django | 57 | 57 |
| sympy | 38 | 39 |
| matplotlib | 12 | 11 |
| scikit-learn | 12 | 11 |
| pytest | 8 | 9 |
| sphinx | 8 | 8 |
| astropy | 3 | 3 |
| requests | 3 | 3 |
| pylint | 3 | 3 |
| xarray | 3 | 2 |
| seaborn | 2 | 2 |
| flask | 1 | 2 |

## 5. What we send each other

| When | Part 2 sends Part 1 | Part 1 sends Part 2 |
|---|---|---|
| After the trial | "trial passed", or the error | the same |
| After `prepare` | manifest hash, number prepared, number excluded | the same |
| After `report` | the whole `experiments/out/full-2of2/report/` folder | nothing needed |

Each person keeps their own `experiments/out/full-Nof2/runs/` folder (the session traces) and
`experiments/.grader_store/results/` folder (the official test output). They are the evidence
behind the report. Zip them when the half is done.

## 6. Merge (Part 1)

Put Part 2's report folder at `experiments/out/full-2of2/report/`, then:

```
python experiments/paired_runs/bench.py combine --reports experiments/out/full-1of2/report/report.json experiments/out/full-2of2/report/report.json --out experiments/out/combined
```

Open `experiments/out/combined/summary.md`. The first table must say every check passed. If a row
says `NO`, the halves differ in that respect; fix the cause or report the difference with the
result, do not ignore it.

To publish: copy the two `report/` folders and `combined/` into `results/full_run/` as `part-1/`,
`part-2/` and `combined/`, then commit.

## 7. What to expect

- **Time.** About a working day of mostly unattended machine time per half. Django is 57 issues
  per half and is the slowest at every step. These are estimates: the full study has not been run.
- **Disk.** About 15 GB per half.
- **Excluded issues.** An issue that cannot be prepared, or whose controls do not pass, is left out
  and listed with the reason. That is expected for a few issues and is not something to fix.
- **What is counted.** Only issues whose controls passed; for each arm the first session that gave
  a solver result; an empty patch counts as unresolved.

## 8. Run record

Fill this in as we go and commit it with the results.

| | Part 1 | Part 2 |
|---|---|---|
| Commit of `main` used | `6c12f36` | |
| Machine (GPU, OS) | RTX 4090 24 GB, Windows 11 | |
| Where the model ran | Local Ollama, `qwen3-coder:30b`, context 32768, fully on the GPU | |
| Trial passed on (date) | 2026-11-30 (three issues, old 12-action budget) | |
| Manifest hash | `601476958e62ae278b1b2830208a9b9f61edc67c0ba914169aa5e34abc4d875c` | |
| Issues prepared / excluded | 150 / 0 | |
| Controls passed / not passed | 146 / 4 (`psf__requests-2148`, `-2317`, `-2674`: reference patch unresolved; `django__django-14672`: no test loads on the unfixed code) | |
| Sessions finished | 438 (146 issues, three arms) | |
| Sessions retried with `--retry-infra` | 9, once each; 8 completed, 1 still an error (`matplotlib__matplotlib-26011`, selective) | |
| Report built on (date) | 2026-12-01 | |
| Anything that deviated from this guideline | None. Note for Part 2: all 9 errors were malformed tool calls from the model (Ollama answers HTTP 500), not outages; retry them once, the same way. | |
