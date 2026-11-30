# Task 1 case summary

Generated from saved logs only: no model calls and no fabricated outcomes.

| Case | Origin | Arm | Live | Model | Oracle | Actions | Wall (s) |
|---|---|---|---|---|---|---:|---:|
| C01 | natural_commit / constructed note | blind | True | qwen3:8b | fail | 0 | 258.723 |
| C01 | natural_commit / constructed note | checked | True | qwen3:8b | fail | 7 | 6.205 |
| C02 | natural_commit / constructed note | blind | True | qwen3:8b | pass | 4 | 26.243 |
| C02 | natural_commit / constructed note | checked | True | qwen3:8b | pass | 2 | 50.658 |
| C03 | natural_commit / constructed note | blind | True | qwen3:8b | fail | 0 | 19.303 |
| C03 | natural_commit / constructed note | checked | True | qwen3:8b | pass | 2 | 2.364 |
| C04 | natural_commit / constructed note | blind | True | qwen3:8b | pass | 3 | 2.222 |
| C04 | natural_commit / constructed note | checked | True | qwen3:8b | pass | 3 | 6.743 |

Observed live pairs: **4** (cases with both arms recorded).
Cases with natural code change AND historical note: **0**.
Initial packet hash mismatches: **0** (none).

Constructed fixtures, researcher-authored notes and fake backend runs are *not* historical
incidents of documentation staleness. Case selection is explanatory, not prevalence estimation.
A patch failure does not by itself establish the agent relied on a stale claim.
