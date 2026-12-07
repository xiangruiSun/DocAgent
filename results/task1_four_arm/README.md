# Task 1: the seven controlled cases in four conditions, one batch

The earlier Task 1 packages were run at different times on different machines (`../task1/`,
`../task1_stale_info/`, `../task1_source_only/`). This package runs all seven cases (C01 to C04,
S01 to S03) again in one batch on one machine, and adds a fourth condition: the adaptive policy
of `experiments/paired_runs/prlib/adaptive.py` applied to the case's stored note.

## Conditions

| Arm in the data | Name in the report | What the agent receives |
|---|---|---|
| `source_only` | No memory | No note. |
| `blind` | Unverified memory | The stored note as written. |
| `checked` | DocAgent, fixed policy | The note after the check; the check is charged one of the eight actions. |
| `adaptive` | DocAgent, full method | The claim is verified before the session at no cost in actions. A claim that no longer holds is listed first, with the recorded fact and the current one, and the note below it is repaired or withheld. |

Each case stores one claim, so the adaptive arm has nothing to rank here. It tests the other two
parts of the full method: verification before the session, and the change digest.

## Setup

- Driver: `experiments/case_studies/cases.py run --arm four`, 8 actions and 180 seconds per session.
  The adaptive arm was added to the driver for this run; the other three arms are unchanged.
- Manifests: `../task1/source/docagent_task1_runpod/cases.json` and
  `../task1_stale_info/source/cases.json`.
- Model: `qwen3:8b` (Q4_K_M) on Ollama 0.40.21, temperature 0, context 16384, thinking off.
- Rounds: three, with seeds 20261119, 20261120 and 20261121. The order of the four arms rotates
  with the position of the case in its manifest.
- Machine: local workstation (NVIDIA RTX 4090), 2026-12-07 00:43 to 01:07 UTC. All 84 sessions
  completed.

## Result

Oracle passes out of three rounds.

| Case | No memory | Unverified memory | DocAgent, fixed | DocAgent, full | Action on the claim |
|---|---|---|---|---|---|
| C01 | 0/3 | 0/3 | 1/3 | 3/3 | withheld |
| C02 | 3/3 | 3/3 | 3/3 | 3/3 | repaired |
| C03 | 3/3 | 0/3 | 3/3 | 3/3 | withheld |
| C04 | 3/3 | 3/3 | 3/3 | 3/3 | kept |
| S01 | 0/3 | 0/3 | 3/3 | 3/3 | repaired |
| S02 | 3/3 | 0/3 | 3/3 | 3/3 | repaired |
| S03 | 0/3 | 0/3 | 0/3 | 0/3 | repaired |
| Total | 12/21 | 6/21 | 16/21 | 18/21 | |

## Reading

- **The two DocAgent conditions differ in one case, C01.** The fixed policy withholds the claim
  without saying what it was about; the agent searches with generic patterns, uses all seven
  actions it has left and names the owner in one round of three. The adaptive context also
  withholds the claim but states what was recorded and that it could not be confirmed, which gives
  the agent the symbol to search for; it names the owner in three actions in every round.
- **Three rounds at temperature 0 are near-duplicates**, so the difference between 16 and 18 is
  one case, not a rate.
- **The earlier runs gave 12, 6 and 17** for the first three conditions. The one differing cell is
  C01 with the fixed policy (2/3 then, 1/3 now); the model server was 0.40.18 or 0.40.19 then and
  0.40.21 now.
- **S03 fails in every condition.** With either DocAgent condition the agent edits the real owner
  in three actions, but its patch is wrong.
- **Cost.** In C02 the agent passes in 4 actions with no memory or unverified memory, 2 with the
  fixed policy and 3 with the full method. In S02 the answer costs 1,760 input tokens with no
  memory, 609 with the fixed policy and 758 with the full method.

## Files

| File | Content |
|---|---|
| `sessions.csv` | One row per session: outcome, actions, tokens, model and limits. `max_actions` is the session limit; in the `checked` arm the agent has one action fewer. |
| `adaptive_contexts.csv` | For each case: the verdict, the action on the claim and the digest line of the adaptive context. |
| `run_info.json` | Start and end time, server version, seeds, driver commit and hash, and exit codes. |

The per-session folders (event logs, answers, patches) are not in this package because their
records contain machine-specific paths; they are with the person who ran the batch.
