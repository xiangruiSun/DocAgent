# Task 1 repeated evaluations

Fixed cases C01-C04, same tasks and oracles as the initial experiment.
Three rounds by default; temperature=0. Fixed round seeds.

| Case | Blind pass / live | Checked pass / live | Pair outcomes |
|---|---|---|---|
| C01 | 0/3 | 2/3 | {'both_fail': 1, 'improved': 2} |
| C02 | 3/3 | 3/3 | {'both_pass': 3} |
| C03 | 0/3 | 3/3 | {'improved': 3} |
| C04 | 3/3 | 3/3 | {'both_pass': 3} |

## Completeness

Primary live sessions: 24/24.
Matched pairs: 12/12.
No missing sessions were filled with synthetic data.
