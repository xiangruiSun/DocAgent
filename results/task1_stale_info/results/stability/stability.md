# Stale-information track: repeated evaluations

Cases S01, S02, S03; arms source_only, blind, checked; model qwen3:8b; temperature 0; round seeds 20261119, 20261120, 20261121.

| Case | Source only pass / live | Blind pass / live | Checked pass / live | Blind vs checked |
|---|---|---|---|---|
| S01 | 0/3 | 0/3 | 3/3 | {'improved': 3} |
| S02 | 3/3 | 0/3 | 3/3 | {'improved': 3} |
| S03 | 0/3 | 0/3 | 0/3 | {'both_fail': 3} |

## Completeness

Live sessions: 27/27.
Blind/checked pairs starting from identical note bytes: 9/9.
Source-only sessions that received no note: 9/9.
No missing session was filled with synthetic data.

Temperature is 0, so rounds can produce identical outputs despite different seeds; they are not independent samples.
