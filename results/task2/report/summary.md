# Paired-run report

Generated 2026-11-28T21:53:00Z from saved artifacts. Model calls made by this report: 0.

Counts, paired differences and traces only. With two to six issues one result moves the estimate a lot; no population-wide speed-up or significance claim. Pilot issues are development runs and are excluded from the paired table. Performance conclusions are pending the held-out study.

## pytest-dev__pytest-11143 (pilot)

Repository pytest-dev/pytest; s `b5ff089d2cc9`, t `6995257cf470`; stale packet `2a2f7e4aa881`.

Environment controls: no official control report found.

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 481 B | pending | **ungraded** | 10 | 0 | 12.4 |
| static_stale | yes | completed_patch | patch, 1090 B | pending | **ungraded** | 12 | 0 | 129.3 |
| selective_stale | yes | completed_patch | patch, 582 B | pending | **ungraded** | 12 | 3 | 18.5 |

## sympy__sympy-12454 (held_out)

Repository sympy/sympy; s `d60497958f6d`, t `d3fcdb72bfcb`; stale packet `48f35d2e508f`.

Environment controls: no official control report found.

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 443 B | pending | **ungraded** | 9 | 0 | 11.4 |
| static_stale | yes | completed_patch | patch, 443 B | pending | **ungraded** | 7 | 0 | 13.5 |
| selective_stale | yes | completed_patch | patch, 438 B | pending | **ungraded** | 10 | 3 | 16.1 |

## pytest-dev__pytest-7373 (held_out)

Repository pytest-dev/pytest; s `f506682abeaa`, t `7b77fc086aab`; stale packet `9a8529eb2f71`.

Environment controls: no official control report found.

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | action_limit | patch, 1005 B | pending | **ungraded** | 12 | 0 | 18.0 |
| static_stale | yes | completed_patch | patch, 1424 B | pending | **ungraded** | 6 | 0 | 17.3 |
| selective_stale | yes | completed_patch | patch, 1368 B | pending | **ungraded** | 9 | 3 | 21.0 |

## pytest-dev__pytest-7432 (held_out)

Repository pytest-dev/pytest; s `e3190604efbb`, t `e6e300e729dd`; stale packet `2d11b732e316`.

Environment controls: no official control report found.

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_empty | empty, 0 B | pending | **unresolved** | 12 | 0 | 23.7 |
| static_stale | yes | completed_patch | patch, 549 B | pending | **ungraded** | 7 | 0 | 19.5 |
| selective_stale | yes | completed_patch | patch, 593 B | pending | **ungraded** | 10 | 3 | 39.3 |

## sphinx-doc__sphinx-8801 (held_out)

Repository sphinx-doc/sphinx; s `375fb52fe402`, t `7ca279e33aeb`; stale packet `d54c1e2a942b`.

Environment controls: no official control report found.

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | action_limit | empty, 0 B | pending | **unresolved** | 12 | 0 | 12.9 |
| static_stale | yes | action_limit | empty, 0 B | pending | **unresolved** | 12 | 0 | 18.6 |
| selective_stale | yes | action_limit | empty, 0 B | pending | **unresolved** | 12 | 3 | 18.8 |

## Primary paired success (held-out issues only)

Held-out issues: 4; complete static/selective pairs: 1; both 0, neither 1, selective only 0, static only 0, missing 3; paired difference 0.0.

Not measured in this run: full current-source rebuild; released DocAgent review-and-sync workflow; fresh-memory arms; rebuild amortisation for H=1,5,20.
