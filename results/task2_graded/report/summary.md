# Paired-run report

Generated 2026-12-01T01:40:07Z from saved artifacts. Model calls made by this report: 0.

Counts, paired differences and traces only. With two to six issues one result moves the estimate a lot; no population-wide speed-up or significance claim. Pilot issues are development runs and are excluded from the paired table. Performance conclusions are pending the held-out study.

## Overview

Issues in this report: 5 (4 held-out, 1 pilot). Evaluator controls passed for 4 of the 4 held-out issues; only those are counted below.

| Arm | Issues | Resolved | Resolve rate | Unresolved patch | No patch | Not graded | Input tokens | Solve hours |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| source_only | 4 | 1 | 25.0% | 1 | 2 | 0 | 168,537 | 0.02 |
| static_stale | 4 | 1 | 25.0% | 2 | 1 | 0 | 219,985 | 0.02 |
| selective_stale | 4 | 1 | 25.0% | 2 | 1 | 0 | 228,651 | 0.03 |

## Primary paired success (held-out issues only)

Held-out issues: 4; controls not established: 0; complete static/selective pairs: 4; both 1, neither 3, selective only 0, static only 0, missing 0; paired difference 0.0; no discordant pair, so no sign test.

### Resolved by repository

| Repository | Issues | source_only | static_stale | selective_stale |
|---|---:|---:|---:|---:|
| pytest-dev/pytest | 2 | 1 | 1 | 1 |
| sphinx-doc/sphinx | 1 | 0 | 0 | 0 |
| sympy/sympy | 1 | 0 | 0 | 0 |

## Issues

| Issue | Role | Stratum | Controls | source_only | static_stale | selective_stale |
|---|---|---|---|---|---|---|
| pytest-dev__pytest-11143 | pilot |  | ok | resolved | resolved | resolved |
| sympy__sympy-12454 | held_out |  | ok | unresolved | unresolved | unresolved |
| pytest-dev__pytest-7373 | held_out |  | ok | resolved | resolved | resolved |
| pytest-dev__pytest-7432 | held_out |  | ok | unresolved | unresolved | unresolved |
| sphinx-doc__sphinx-8801 | held_out |  | ok | unresolved | unresolved | unresolved |

## pytest-dev__pytest-11143 (pilot)

Repository pytest-dev/pytest; s `b5ff089d2cc9`, t `6995257cf470`; stale packet `2a2f7e4aa881`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 481 B | resolved | **resolved** | 10 | 0 | 12.4 |
| static_stale | yes | completed_patch | patch, 1090 B | resolved | **resolved** | 12 | 0 | 129.3 |
| selective_stale | yes | completed_patch | patch, 582 B | resolved | **resolved** | 12 | 3 | 18.5 |

## sympy__sympy-12454 (held_out)

Repository sympy/sympy; s `d60497958f6d`, t `d3fcdb72bfcb`; stale packet `48f35d2e508f`.

Environment controls: base **ok** (unresolved, 2 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 443 B | unresolved | **unresolved** | 9 | 0 | 11.4 |
| static_stale | yes | completed_patch | patch, 443 B | unresolved | **unresolved** | 7 | 0 | 13.5 |
| selective_stale | yes | completed_patch | patch, 438 B | unresolved | **unresolved** | 10 | 3 | 16.1 |

## pytest-dev__pytest-7373 (held_out)

Repository pytest-dev/pytest; s `f506682abeaa`, t `7b77fc086aab`; stale packet `9a8529eb2f71`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | action_limit | patch, 1005 B | resolved | **resolved** | 12 | 0 | 18.0 |
| static_stale | yes | completed_patch | patch, 1424 B | resolved | **resolved** | 6 | 0 | 17.3 |
| selective_stale | yes | completed_patch | patch, 1368 B | resolved | **resolved** | 9 | 3 | 21.0 |

## pytest-dev__pytest-7432 (held_out)

Repository pytest-dev/pytest; s `e3190604efbb`, t `e6e300e729dd`; stale packet `2d11b732e316`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_empty | empty, 0 B | not_graded_empty_patch | **unresolved** | 12 | 0 | 23.7 |
| static_stale | yes | completed_patch | patch, 549 B | unresolved | **unresolved** | 7 | 0 | 19.5 |
| selective_stale | yes | completed_patch | patch, 593 B | unresolved | **unresolved** | 10 | 3 | 39.3 |

## sphinx-doc__sphinx-8801 (held_out)

Repository sphinx-doc/sphinx; s `375fb52fe402`, t `7ca279e33aeb`; stale packet `d54c1e2a942b`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | action_limit | empty, 0 B | not_graded_empty_patch | **unresolved** | 12 | 0 | 12.9 |
| static_stale | yes | action_limit | empty, 0 B | not_graded_empty_patch | **unresolved** | 12 | 0 | 18.6 |
| selective_stale | yes | action_limit | empty, 0 B | not_graded_empty_patch | **unresolved** | 12 | 3 | 18.8 |

Not measured in this run: full current-source rebuild; released DocAgent review-and-sync workflow; fresh-memory arms; rebuild amortisation for H=1,5,20.
