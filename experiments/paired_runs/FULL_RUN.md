# Running the full SWE-bench Lite study in two halves

All 300 SWE-bench Lite test issues, three arms each, split between two people. Each person runs
150 issues on whatever compute they have, then the two reports are merged.

Every command below is run from the repository root. Replace `1of2` and `1/2` with `2of2` and
`2/2` for the second person. Nothing here starts on its own, and every step can be stopped and
started again without repeating finished work.

You need Python 3.10 or newer and Git; no Python packages. On Windows, if `python` opens the
Microsoft Store, use `py` or the full path of your Python in its place.

## The whole process on one screen

| Step | What it does | Command | Where it runs |
|---|---|---|---|
| 1 | Check the machine | `bench.py doctor` | your machine |
| 2 | Trial on 3 issues | steps 3 to 7 with `--limit 3` | as below |
| 3 | Prepare your half | `bench.py prepare --all --shard 1/2` | your machine, CPU only |
| 4 | Evaluator controls | `bench.py grade --batch --controls --push` | GitHub Actions, or local Docker |
| 5 | Solver sessions | `bench.py run --batch --require-controls` | the model: local GPU, local CPU, cloud GPU or hosted API |
| 6 | Grade the patches | `bench.py grade --batch --push` | GitHub Actions, or local Docker |
| 7 | Your half's report | `bench.py report` | your machine |
| 8 | Merge both halves | `bench.py combine` | one person's machine |

## What both people must agree on first

The two halves are only one study if they were run the same way. `combine` checks this and says so
in its report, but it is cheaper to agree before starting.

1. **The same commit of this repository.** Both pull the same commit before step 3.
2. **`study.full.json` unchanged.** It fixes the dataset revision, the seed, the budget per session
   (30 actions, 900 s) and the three-check limit. If you want to change any of them, change the file
   once, commit it, and have both people use that commit.
3. **The same model.** Same model name and the same build. `qwen3-coder:30b` from Ollama on both
   sides is the same model wherever it runs. The Ollama build and a hosted API version of "the same"
   model are usually different quantizations, so do not mix them across halves.
4. **Who takes which half.** One person is `1/2`, the other `2/2`. The split is computed from the
   pinned dataset and the seed, so both machines produce the same two lists without exchanging
   files. Each repository is divided evenly between the halves.
5. **Push access for grading.** Grading on GitHub Actions needs each person to push branches named
   `grading/...` to the Git remote called `origin`. Either add the second person as a collaborator
   on the repository, or have them work in their own fork with Actions enabled in the fork's
   settings; their grading then runs in the fork. Local Docker grading needs no push access.

## Where things can run

The harness itself (preparing, driving sessions, reporting) is plain Python and needs no GPU. Two
things need real compute: the model, and the Docker test runs for grading. Each can be local or
online, independently.

### The model (step 5)

| Your situation | Backend file to start from | What to change |
|---|---|---|
| A GPU with 24 GB of VRAM in this machine | `experiments/backends/backend.ollama-local.json` | Nothing. Run `ollama pull qwen3-coder:30b` first. |
| No GPU, CPU only | `experiments/backends/backend.ollama-local.json` | Nothing in the file, but read the note on CPU below. |
| A rented or remote GPU machine | `experiments/backends/backend.ollama-remote.json` | Put the machine's address in `base_url`, or open an SSH tunnel and use the local file. |
| A hosted API, or your own vLLM / llama.cpp server | `experiments/backends/backend.openai-compatible.json` | `base_url`, `model`, and export the key in the variable named by `api_key_env`. |

Copy the file you need to `experiments/out/backend.json` and edit the copy. That folder is ignored
by Git, so an address or a provider name never gets committed. A key never goes in the file at
all: only the name of the environment variable that holds it.

**A rented GPU machine, in practice.** There are two ways to use one:

- *Run everything on it.* Clone the repository there, install Ollama, pull the model, and follow
  this guide on that machine with `backend.ollama-local.json`. This is the simplest and is what
  the five-issue run used.
- *Use it only for the model.* On the remote machine start Ollama and pull the model. On your own
  machine run `ssh -N -L 11434:127.0.0.1:11434 user@remote-host` in a second terminal and use
  `backend.ollama-local.json` unchanged. The harness and all files stay on your machine.

**CPU only.** It works, and it is slow: a 30B model on CPU answers at a few tokens per second. The
session budget is 900 s of wall-clock time, so on a slow machine sessions end because the clock ran
out and not because the model used its 30 actions. That half would then not be comparable with a
half run on a GPU. If either person has no GPU, the practical choices are a hosted or rented GPU
for the model (the harness still runs on the CPU machine), or both people agreeing on a larger
`time_s` in `study.full.json` before preparing.

### Grading (steps 4 and 6)

| Your situation | Use |
|---|---|
| No Docker (Windows without WSL, a laptop) | GitHub Actions: add `--push` to the grade commands. Free for a public repository. |
| Linux, WSL or a cloud machine with Docker and about 60 GB of free disk | Local: add `--route local`. Install the harness once with `pip install "git+https://github.com/SWE-bench/SWE-bench@87ab1f6ced28f75ba73ca899dc759b019310944a"`. |

GitHub Actions grades several groups of issues at the same time, so it is much faster than one
local Docker host. Both routes run the same grader script and give the same files.

## Step 1: check the machine

```
python experiments/paired_runs/bench.py doctor --config experiments/paired_runs/study.full.json --backend experiments/out/backend.json --live
```

It prints one line per check: Python, git, free disk, GPU, Docker, whether the pipeline is
committed, whether the dataset can be fetched, whether the model endpoint answers and has the
model, and with `--live` how long one small model call takes and how much of the model is on the
GPU. Lines starting with `FAIL` must be fixed. Lines starting with `info` tell you which of the
options above apply to this machine.

## Step 2: a trial on three issues

Do steps 3 to 7 once with `--limit 3` and a separate folder before starting the real half. It takes
about half an hour, most of it waiting, and shows that pushing, grading and the model all work for
you. This is also the first time the batch grading runs on GitHub Actions, so do not skip it.

```
python experiments/paired_runs/bench.py prepare --config experiments/paired_runs/study.full.json --out experiments/out/trial-1of2/prepared --all --shard 1/2 --limit 3
python experiments/paired_runs/bench.py grade --manifest experiments/out/trial-1of2/prepared/frozen.json --batch --controls --push --wait-s 1800
python experiments/paired_runs/bench.py run --manifest experiments/out/trial-1of2/prepared/frozen.json --backend experiments/out/backend.json --batch --require-controls
python experiments/paired_runs/bench.py grade --manifest experiments/out/trial-1of2/prepared/frozen.json --batch --push --wait-s 1800
python experiments/paired_runs/bench.py report --manifest experiments/out/trial-1of2/prepared/frozen.json --out experiments/out/trial-1of2/report
```

Open `experiments/out/trial-1of2/report/summary.md`. If it shows three issues with controls `ok`
and an outcome in every arm, you are ready. Trial sessions do not count toward the study.

## Step 3: prepare your half

```
python experiments/paired_runs/bench.py prepare --config experiments/paired_runs/study.full.json --out experiments/out/full-1of2/prepared --all --shard 1/2
```

For each of your 150 issues this clones the repository (once per repository), takes the snapshot
the issue starts from and one at least 30 days older, builds the memory from the older one, and
writes the stale packet. It makes no model call. It prints one line per issue.

- It can be interrupted. Run the same command again and finished issues are reused.
- An issue that cannot be prepared (for example no commit old enough) is left out and listed with
  the reason in `prepared/screening_log.json`. Nothing is left out because of how a solver did.
- The last lines print your manifest hash and the size and hash of both halves. **Both people
  should see the same two list hashes.** If not, you are not on the same commit or dataset.
- Once `frozen.json` exists the command refuses to rebuild it, because sessions and grades are tied
  to it.

Each issue is also given a stratum at this point, from the issue text and the code change only:
`named_drift_exposed` (a claim the issue names went stale and reached the packet),
`named_drift_not_exposed` (it went stale but was not routed) or `no_named_drift`. The report breaks
the result down by stratum.

## Step 4: evaluator controls, before any solver session

```
python experiments/paired_runs/bench.py grade --manifest experiments/out/full-1of2/prepared/frozen.json --batch --controls --push
```

For every issue this asks the official harness two things: do the target tests fail on the
unmodified code, and does the reference patch make them pass. An issue where either answer is no
cannot be graded fairly and is not run.

With `--push`, the requests go to GitHub in groups of six issues per branch, and each branch is
graded by its own runner. Run the same command again later to read the reports back (add
`--wait-s 1800` to make it wait). It prints how many issues are graded, how many are still
running, and which controls did not pass. It exits with code 3 until everything is graded.

The pipeline code must be committed before pushing: the runner executes the committed grader.

## Step 5: solver sessions

```
python experiments/paired_runs/bench.py run --manifest experiments/out/full-1of2/prepared/frozen.json --backend experiments/out/backend.json --batch --require-controls
```

Three sessions per issue (no memory, stale memory as written, stale memory after the claim check),
one after another, in an order that is shuffled per issue. One line is printed per session.

- **Stop and resume freely.** Run the same command again; finished sessions are never repeated.
- **Work in pieces** with `--limit 25`: it runs the next 25 issues that still need a session.
- **If the model endpoint goes down**, the batch stops after six sessions in a row without a solver
  result. Fix the endpoint, then run the same command with `--retry-infra` added. Only sessions that
  ended with an infrastructure error are run again; a session that produced a result, good or bad,
  is never rerun.
- **Do not change the backend file** after the first real session. A different model or setting
  for part of a half is refused.
- The three arms of an issue use one unpacked copy of the repository. Before each arm, git must
  confirm the copy is back at its single commit with nothing modified, untracked or ignored;
  otherwise it is unpacked again. The copy is deleted when the issue is done.
- `--require-controls` holds back issues whose controls have not passed. If controls are still
  being graded, run step 4 again first.

## Step 6: grade the patches

```
python experiments/paired_runs/bench.py grade --manifest experiments/out/full-1of2/prepared/frozen.json --batch --push
```

Same mechanics as step 4. It sends the three recorded patches of every issue whose sessions are all
finished. You can run it while step 5 is still going: it sends what is ready and reports the rest as
waiting. Run it again to read the reports back. An empty patch is recorded as unresolved without a
test run, as the official harness does.

## Step 7: your half's report

```
python experiments/paired_runs/bench.py report --manifest experiments/out/full-1of2/prepared/frozen.json --out experiments/out/full-1of2/report
```

This reads saved files only. `summary.md` has the totals per arm, the paired static-against-selective
table, the breakdown by stratum and by repository, and one row per issue. `per_issue.csv` has one
row per session. `report.json` is what the other person needs.

## Step 8: merge the two halves

One person collects both `report.json` files and runs:

```
python experiments/paired_runs/bench.py combine --reports experiments/out/full-1of2/report/report.json path/to/other/report.json --out experiments/out/combined
```

`combined/summary.md` starts with a table that answers "are the two halves comparable?": same
dataset, same budget, same harness, same memory builder, same model, the two halves cover the split
exactly once, and every session was a live call. If a check fails the report still merges and the
command exits with code 4, so the difference is visible and not hidden.

To keep the results, copy each half's `report/` folder and the `combined/` folder into
`results/full_run/` and commit them. The session traces (`experiments/out/full-1of2/runs/`) and
the official test output (`experiments/.grader_store/results/`) are the evidence behind the report;
keep them, zipped if they are large.

## How long it takes

The full study has not been run yet. These figures come from the five graded issues (model time,
grading time) and from a trial on eight issues on a Windows machine (preparation and workspace
time), so treat the totals as estimates.

| Step | Measured per issue | For one half (150 issues) |
|---|---|---|
| Prepare | 5 s for a small repository, 30 s for astropy, 83 s for Django on Windows; faster on Linux | 2 to 3 hours, plus the first download of the repositories (about 3 GB) |
| Controls | about 1 minute of runner time | under an hour with parallel runners |
| Solver: model time | about 80 s for the three arms with `qwen3-coder:30b` on a 24 GB GPU under the earlier 12-action budget; not yet measured with 30 actions | 3 to 4 hours at 12 actions, so plan for 6 to 8 at 30 |
| Solver: unpacking the repository | 16 s for astropy, 43 s for matplotlib, 69 s for Django on Windows, once per issue | 1.5 to 2 hours on Windows, much less on Linux |
| Grade patches | about 1.5 minutes of runner time | under an hour with parallel runners |

So one half is roughly a working day of mostly unattended machine time, and it can be spread over
several sittings. Django is 57 of the 150 issues in each half and is the slowest repository at
every step; no Django issue has been graded yet, so its grading time is unknown.

Disk: plan for about 15 GB per half (repository clones, two snapshots per issue, traces).

## When something goes wrong

| What you see | What to do |
|---|---|
| `doctor` says the hub serves another dataset revision | Copy `experiments/.cache/datasets/` and `experiments/.grader_store/datasets/` from the other person, then prepare. |
| `commit the pipeline before pushing a grading request` | You have uncommitted changes under `experiments/` or `.github/`. Commit or undo them. |
| Push is rejected | You have no write access to the repository. Ask to be added, or grade with `--route local`. |
| Grading stays "sent and pending" for a long time | Open the Actions tab of the repository and look at the `SWE-bench official grading` runs. A failed run can be restarted there with "Re-run jobs"; reports already written are kept. |
| A control did not pass | Nothing to do. That issue is not run and is listed in the report as not established. |
| `already has an attempt under a different solver configuration` | The backend file changed during the half. Put it back. |
| `doctor` fails on "Windows path length", or a file cannot be created on Windows | Move the repository to a short folder such as `C:\src\DocAgent`, keep `--out` as short as in this guide, or enable long paths in Windows. The temporary workspaces can be moved with the environment variable `DOCAGENT_BENCH_WORK`, for example `C:\w`. |
| Two runs on the same machine at once | Allowed only for different `--out` folders. Never start the same half twice at the same time. |
| The batch stopped with "sessions in a row failed" | The model endpoint is down. Check with `doctor --live`, then rerun with `--retry-infra`. |

## What is counted

- Only held-out issues whose two controls passed.
- For each arm of each issue, the first session that ended with a solver result. Later sessions
  never replace it.
- A session with an empty patch counts as unresolved.
- The static-against-selective comparison is paired: the report gives both resolved, neither,
  selective only and static only, and an exact sign test on the two discordant counts.
- One session per cell at temperature 0 and one seed. The study measures these three conditions
  on this model; it does not measure a fresh-memory arm or the cost of rebuilding memory.
