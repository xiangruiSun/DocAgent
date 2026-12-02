# Paired-run report

Generated 2026-12-02T06:41:36Z from saved artifacts. Model calls made by this report: 0.

Counts and paired differences from one session per cell at a fixed seed and temperature 0. The static/selective comparison rests on the discordant pairs; the sign test is descriptive. Only issues whose evaluator controls passed are counted. Pilot issues are development runs and are excluded.

## Overview

Issues in this report: 13 (13 held-out, 0 pilot). Evaluator controls passed for 13 of the 13 held-out issues; only those are counted below.

| Arm | Issues | Resolved | Resolve rate | Unresolved patch | No patch | Not graded | Input tokens | Solve hours |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| source_only | 13 | 6 | 46.2% | 1 | 6 | 0 | 1,224,146 | 0.68 |
| static_stale | 13 | 7 | 53.8% | 2 | 4 | 0 | 1,653,131 | 0.43 |
| selective_stale | 13 | 7 | 53.8% | 2 | 4 | 0 | 1,276,102 | 0.66 |

## Primary paired success (held-out issues only)

Held-out issues: 13; controls not established: 0; complete static/selective pairs: 13; both 7, neither 6, selective only 0, static only 0, missing 0; paired difference 0.0; no discordant pair, so no sign test.

### Resolved by repository

| Repository | Issues | source_only | static_stale | selective_stale |
|---|---:|---:|---:|---:|
| astropy/astropy | 1 | 1 | 1 | 1 |
| django/django | 4 | 2 | 3 | 3 |
| matplotlib/matplotlib | 1 | 1 | 1 | 1 |
| pytest-dev/pytest | 1 | 0 | 0 | 0 |
| scikit-learn/scikit-learn | 3 | 1 | 1 | 1 |
| sphinx-doc/sphinx | 2 | 1 | 1 | 1 |
| sympy/sympy | 1 | 0 | 0 | 0 |

## Issues

| Issue | Role | Stratum | Controls | source_only | static_stale | selective_stale |
|---|---|---|---|---|---|---|
| django__django-12700 | held_out |  | ok | resolved | resolved | resolved |
| sympy__sympy-15011 | held_out |  | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-14087 | held_out |  | ok | unresolved | unresolved | unresolved |
| django__django-11422 | held_out |  | ok | resolved | resolved | resolved |
| astropy__astropy-14995 | held_out |  | ok | resolved | resolved | resolved |
| matplotlib__matplotlib-23913 | held_out |  | ok | resolved | resolved | resolved |
| pytest-dev__pytest-5495 | held_out |  | ok | unresolved | unresolved | unresolved |
| sphinx-doc__sphinx-7686 | held_out |  | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-10949 | held_out |  | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-11040 | held_out |  | ok | resolved | resolved | resolved |
| django__django-12589 | held_out |  | ok | unresolved | unresolved | unresolved |
| django__django-13757 | held_out |  | ok | unresolved | resolved | resolved |
| sphinx-doc__sphinx-8713 | held_out |  | ok | resolved | resolved | resolved |

## django__django-12700 (held_out)

Repository django/django; s `3ca9df51c779`, t `d51c50d836c5`; stale packet `55f9b05f91ee`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 701 B | resolved | **resolved** | 11 | 0 | 34.5 |
| static_stale | yes | completed_patch | patch, 597 B | resolved | **resolved** | 5 | 0 | 9.4 |
| selective_stale | yes | completed_patch | patch, 1024 B | resolved | **resolved** | 9 | 3 | 7.8 |

## sympy__sympy-15011 (held_out)

Repository sympy/sympy; s `888f16155784`, t `b7c5ba2bf3ff`; stale packet `c6141d248a8d`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_empty | empty, 0 B | not_graded_empty_patch | **unresolved** | 30 | 0 | 35.8 |
| static_stale | yes | action_limit | empty, 0 B | not_graded_empty_patch | **unresolved** | 30 | 0 | 211.6 |
| selective_stale | NO (fake) | budget_exhausted | empty, 0 B | not_graded_empty_patch | **unresolved** | 30 | 3 | 210.1 |

## scikit-learn__scikit-learn-14087 (held_out)

Repository scikit-learn/scikit-learn; s `037ee933af48`, t `a5743ed36fbd`; stale packet `f33bf740f508`.

Environment controls: base **ok** (unresolved, 3 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 730 B | unresolved | **unresolved** | 6 | 0 | 11.8 |
| static_stale | yes | completed_patch | patch, 730 B | unresolved | **unresolved** | 8 | 0 | 11.5 |
| selective_stale | yes | completed_patch | patch, 730 B | unresolved | **unresolved** | 20 | 3 | 113.4 |

## django__django-11422 (held_out)

Repository django/django; s `682cdf6cab8c`, t `df46b329e090`; stale packet `5527b241ae9b`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 1106 B | resolved | **resolved** | 12 | 0 | 51.1 |
| static_stale | yes | completed_patch | patch, 1127 B | resolved | **resolved** | 8 | 0 | 19.9 |
| selective_stale | yes | completed_patch | patch, 1156 B | resolved | **resolved** | 9 | 3 | 18.8 |

## astropy__astropy-14995 (held_out)

Repository astropy/astropy; s `67f80acae14f`, t `b16c7d12ccbc`; stale packet `89f1ee6ffafb`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 670 B | resolved | **resolved** | 15 | 0 | 22.4 |
| static_stale | yes | completed_patch | patch, 641 B | resolved | **resolved** | 5 | 0 | 6.5 |
| selective_stale | yes | completed_patch | patch, 641 B | resolved | **resolved** | 8 | 3 | 6.9 |

## matplotlib__matplotlib-23913 (held_out)

Repository matplotlib/matplotlib; s `a2ddfc0c0fe9`, t `5c4595267ccd`; stale packet `d85c6c5d77d3`.

Environment controls: base **ok** (unresolved, 2 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 1149 B | resolved | **resolved** | 19 | 0 | 24.1 |
| static_stale | yes | completed_patch | patch, 1260 B | resolved | **resolved** | 23 | 0 | 43.0 |
| selective_stale | yes | completed_patch | patch, 1231 B | resolved | **resolved** | 20 | 3 | 23.5 |

## pytest-dev__pytest-5495 (held_out)

Repository pytest-dev/pytest; s `83ec0228d1fd`, t `1aefb24b37c3`; stale packet `e3d7cd2ed53c`.

Environment controls: base **ok** (unresolved, 2 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_empty | empty, 0 B | not_graded_empty_patch | **unresolved** | 22 | 0 | 444.3 |
| static_stale | yes | completed_empty | empty, 0 B | not_graded_empty_patch | **unresolved** | 15 | 0 | 460.4 |
| selective_stale | yes | completed_empty | empty, 0 B | not_graded_empty_patch | **unresolved** | 17 | 3 | 542.4 |

## sphinx-doc__sphinx-7686 (held_out)

Repository sphinx-doc/sphinx; s `8c7faed6fcbc`, t `752d3285d250`; stale packet `8b85f5080eff`.

Environment controls: base **ok** (unresolved, 2 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_empty | empty, 0 B | not_graded_empty_patch | **unresolved** | 22 | 0 | 404.9 |
| static_stale | yes | completed_empty | empty, 0 B | not_graded_empty_patch | **unresolved** | 17 | 0 | 390.0 |
| selective_stale | yes | completed_empty | empty, 0 B | not_graded_empty_patch | **unresolved** | 6 | 3 | 425.0 |

## scikit-learn__scikit-learn-10949 (held_out)

Repository scikit-learn/scikit-learn; s `5e26bf902621`, t `3b5abf76597c`; stale packet `e46249f0430e`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | action_limit | empty, 0 B | not_graded_empty_patch | **unresolved** | 30 | 0 | 738.0 |
| static_stale | yes | completed_patch | patch, 829 B | unresolved | **unresolved** | 7 | 0 | 22.7 |
| selective_stale | NO (fake) | completed_patch | patch, 807 B | unresolved | **unresolved** | 15 | 3 | 186.7 |

## scikit-learn__scikit-learn-11040 (held_out)

Repository scikit-learn/scikit-learn; s `5cf3fb70a1a4`, t `96a02f393495`; stale packet `c664140ec50c`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 2256 B | resolved | **resolved** | 30 | 0 | 188.8 |
| static_stale | yes | completed_patch | patch, 1359 B | resolved | **resolved** | 30 | 0 | 72.7 |
| selective_stale | yes | completed_patch | patch, 1259 B | resolved | **resolved** | 13 | 3 | 15.4 |

## django__django-12589 (held_out)

Repository django/django; s `c574bec0929c`, t `895f28f9cbed`; stale packet `d098f300fa64`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | action_limit | empty, 0 B | not_graded_empty_patch | **unresolved** | 30 | 0 | 95.2 |
| static_stale | yes | action_limit | empty, 0 B | not_graded_empty_patch | **unresolved** | 30 | 0 | 60.8 |
| selective_stale | yes | completed_empty | empty, 0 B | not_graded_empty_patch | **unresolved** | 30 | 3 | 357.6 |

## django__django-13757 (held_out)

Repository django/django; s `a8473b4d3487`, t `3f140dde51c0`; stale packet `171656254671`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_empty | empty, 0 B | not_graded_empty_patch | **unresolved** | 13 | 0 | 399.8 |
| static_stale | yes | completed_patch | patch, 1451 B | resolved | **resolved** | 24 | 0 | 202.9 |
| selective_stale | yes | completed_patch | patch, 1442 B | resolved | **resolved** | 16 | 3 | 417.2 |

## sphinx-doc__sphinx-8713 (held_out)

Repository sphinx-doc/sphinx; s `dc63eaf196d3`, t `3ed7590ed411`; stale packet `0732acb48542`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 948 B | resolved | **resolved** | 6 | 0 | 5.9 |
| static_stale | yes | completed_patch | patch, 919 B | resolved | **resolved** | 16 | 0 | 19.5 |
| selective_stale | yes | completed_patch | patch, 948 B | resolved | **resolved** | 25 | 3 | 38.3 |

Not measured in this run: full current-source rebuild; released DocAgent review-and-sync workflow; fresh-memory arms; rebuild amortisation for H=1,5,20.
