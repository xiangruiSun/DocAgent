# Task 1 case summary

Generated from saved logs only: no model calls and no fabricated outcomes.

| Case | Origin | Arm | Live | Model | Oracle | Actions | Wall (s) |
|---|---|---|---|---|---|---:|---:|
| C02 | natural_commit / constructed note | blind | True | qwen3:8b | pass | 4 | 4.634 |
| C02 | natural_commit / constructed note | checked | True | qwen3:8b | pass | 2 | 2.853 |
| C04 | natural_commit / constructed note | blind | True | qwen3:8b | pass | 3 | 2.251 |
| C04 | natural_commit / constructed note | checked | True | qwen3:8b | pass | 3 | 2.274 |

Observed live pairs: **2** (cases with both arms recorded).
Cases with natural code change AND historical note: **0**.
Initial packet hash mismatches: **0** (none).

Constructed fixtures, researcher-authored notes and fake backend runs are *not* historical
incidents of documentation staleness. Case selection is explanatory, not prevalence estimation.
A patch failure does not by itself establish the agent relied on a stale claim.
