# Paired-run report

Generated 2026-12-02T06:41:36Z from saved artifacts. Model calls made by this report: 0.

Counts and paired differences from one session per cell at a fixed seed and temperature 0. The static/selective comparison rests on the discordant pairs; the sign test is descriptive. Only issues whose evaluator controls passed are counted. Pilot issues are development runs and are excluded.

## Overview

Issues in this report: 13 (13 held-out, 0 pilot). Evaluator controls passed for 13 of the 13 held-out issues; only those are counted below.

| Arm | Issues | Resolved | Resolve rate | Unresolved patch | No patch | Not graded | Input tokens | Solve hours |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| source_only | 13 | 6 | 46.2% | 2 | 5 | 0 | 1,005,657 | 0.50 |
| static_stale | 13 | 8 | 61.5% | 3 | 2 | 0 | 1,562,338 | 0.43 |
| selective_stale | 13 | 6 | 46.2% | 2 | 5 | 0 | 1,549,033 | 0.64 |

## Primary paired success (held-out issues only)

Held-out issues: 13; controls not established: 0; complete static/selective pairs: 13; both 6, neither 5, selective only 0, static only 2, missing 0; paired difference -0.154; exact sign test on the discordant pairs p = 0.5.

### Resolved by repository

| Repository | Issues | source_only | static_stale | selective_stale |
|---|---:|---:|---:|---:|
| astropy/astropy | 1 | 1 | 1 | 1 |
| django/django | 4 | 2 | 4 | 2 |
| matplotlib/matplotlib | 1 | 1 | 1 | 1 |
| pytest-dev/pytest | 1 | 0 | 0 | 0 |
| scikit-learn/scikit-learn | 3 | 1 | 1 | 1 |
| sphinx-doc/sphinx | 2 | 1 | 1 | 1 |
| sympy/sympy | 1 | 0 | 0 | 0 |

## Issues

| Issue | Role | Stratum | Controls | source_only | static_stale | selective_stale |
|---|---|---|---|---|---|---|
| django__django-12700 | held_out |  | ok | resolved | resolved | unresolved |
| sympy__sympy-15011 | held_out |  | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-14087 | held_out |  | ok | unresolved | unresolved | unresolved |
| django__django-11422 | held_out |  | ok | resolved | resolved | resolved |
| astropy__astropy-14995 | held_out |  | ok | resolved | resolved | resolved |
| matplotlib__matplotlib-23913 | held_out |  | ok | resolved | resolved | resolved |
| pytest-dev__pytest-5495 | held_out |  | ok | unresolved | unresolved | unresolved |
| sphinx-doc__sphinx-7686 | held_out |  | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-10949 | held_out |  | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-11040 | held_out |  | ok | resolved | resolved | resolved |
| django__django-12589 | held_out |  | ok | unresolved | resolved | unresolved |
| django__django-13757 | held_out |  | ok | unresolved | resolved | resolved |
| sphinx-doc__sphinx-8713 | held_out |  | ok | resolved | resolved | resolved |

## django__django-12700 (held_out)

Repository django/django; s `3ca9df51c779`, t `d51c50d836c5`; stale packet `55f9b05f91ee`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 699 B | resolved | **resolved** | 6 | 0 | 12.8 |
| static_stale | yes | completed_patch | patch, 602 B | resolved | **resolved** | 5 | 0 | 9.4 |
| selective_stale | yes | completed_patch | patch, 916 B | unresolved | **unresolved** | 8 | 3 | 8.3 |

## sympy__sympy-15011 (held_out)

Repository sympy/sympy; s `888f16155784`, t `b7c5ba2bf3ff`; stale packet `c6141d248a8d`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | NO (fake) | budget_exhausted | empty, 0 B | not_graded_empty_patch | **unresolved** | 30 | 0 | 209.1 |
| static_stale | yes | action_limit | patch, 642 B | unresolved | **unresolved** | 30 | 0 | 88.1 |
| selective_stale | yes | action_limit | empty, 0 B | not_graded_empty_patch | **unresolved** | 30 | 3 | 99.9 |

## scikit-learn__scikit-learn-14087 (held_out)

Repository scikit-learn/scikit-learn; s `037ee933af48`, t `a5743ed36fbd`; stale packet `f33bf740f508`.

Environment controls: base **ok** (unresolved, 3 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 730 B | unresolved | **unresolved** | 10 | 0 | 28.3 |
| static_stale | yes | completed_patch | patch, 730 B | unresolved | **unresolved** | 10 | 0 | 15.4 |
| selective_stale | yes | completed_patch | patch, 730 B | unresolved | **unresolved** | 9 | 3 | 14.4 |

## django__django-11422 (held_out)

Repository django/django; s `682cdf6cab8c`, t `df46b329e090`; stale packet `5527b241ae9b`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 1021 B | resolved | **resolved** | 4 | 0 | 17.9 |
| static_stale | yes | completed_patch | patch, 1129 B | resolved | **resolved** | 10 | 0 | 21.8 |
| selective_stale | yes | completed_patch | patch, 1127 B | resolved | **resolved** | 9 | 3 | 11.2 |

## astropy__astropy-14995 (held_out)

Repository astropy/astropy; s `67f80acae14f`, t `b16c7d12ccbc`; stale packet `89f1ee6ffafb`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 641 B | resolved | **resolved** | 6 | 0 | 9.1 |
| static_stale | yes | completed_patch | patch, 670 B | resolved | **resolved** | 6 | 0 | 10.2 |
| selective_stale | yes | completed_patch | patch, 641 B | resolved | **resolved** | 9 | 3 | 8.4 |

## matplotlib__matplotlib-23913 (held_out)

Repository matplotlib/matplotlib; s `a2ddfc0c0fe9`, t `5c4595267ccd`; stale packet `d85c6c5d77d3`.

Environment controls: base **ok** (unresolved, 2 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 1140 B | resolved | **resolved** | 26 | 0 | 49.6 |
| static_stale | yes | completed_patch | patch, 1315 B | resolved | **resolved** | 30 | 0 | 66.6 |
| selective_stale | yes | completed_patch | patch, 1231 B | resolved | **resolved** | 29 | 3 | 377.7 |

## pytest-dev__pytest-5495 (held_out)

Repository pytest-dev/pytest; s `83ec0228d1fd`, t `1aefb24b37c3`; stale packet `e3d7cd2ed53c`.

Environment controls: base **ok** (unresolved, 2 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_empty | empty, 0 B | not_graded_empty_patch | **unresolved** | 17 | 0 | 503.3 |
| static_stale | yes | completed_empty | empty, 0 B | not_graded_empty_patch | **unresolved** | 13 | 0 | 459.0 |
| selective_stale | yes | completed_empty | empty, 0 B | not_graded_empty_patch | **unresolved** | 18 | 3 | 435.6 |

## sphinx-doc__sphinx-7686 (held_out)

Repository sphinx-doc/sphinx; s `8c7faed6fcbc`, t `752d3285d250`; stale packet `8b85f5080eff`.

Environment controls: base **ok** (unresolved, 2 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_empty | empty, 0 B | not_graded_empty_patch | **unresolved** | 18 | 0 | 377.8 |
| static_stale | yes | completed_empty | empty, 0 B | not_graded_empty_patch | **unresolved** | 20 | 0 | 508.9 |
| selective_stale | yes | completed_empty | empty, 0 B | not_graded_empty_patch | **unresolved** | 24 | 3 | 473.8 |

## scikit-learn__scikit-learn-10949 (held_out)

Repository scikit-learn/scikit-learn; s `5e26bf902621`, t `3b5abf76597c`; stale packet `e46249f0430e`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 760 B | unresolved | **unresolved** | 7 | 0 | 8.3 |
| static_stale | yes | completed_patch | patch, 1746 B | unresolved | **unresolved** | 19 | 0 | 113.7 |
| selective_stale | yes | completed_empty | empty, 0 B | not_graded_empty_patch | **unresolved** | 28 | 3 | 380.4 |

## scikit-learn__scikit-learn-11040 (held_out)

Repository scikit-learn/scikit-learn; s `5cf3fb70a1a4`, t `96a02f393495`; stale packet `c664140ec50c`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 2167 B | resolved | **resolved** | 27 | 0 | 66.9 |
| static_stale | yes | completed_patch | patch, 1397 B | resolved | **resolved** | 24 | 0 | 104.5 |
| selective_stale | yes | completed_patch | patch, 1393 B | resolved | **resolved** | 30 | 3 | 110.0 |

## django__django-12589 (held_out)

Repository django/django; s `c574bec0929c`, t `895f28f9cbed`; stale packet `d098f300fa64`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | action_limit | empty, 0 B | not_graded_empty_patch | **unresolved** | 30 | 0 | 75.9 |
| static_stale | yes | completed_patch | patch, 1579 B | resolved | **resolved** | 30 | 0 | 80.3 |
| selective_stale | yes | action_limit | empty, 0 B | not_graded_empty_patch | **unresolved** | 30 | 3 | 74.6 |

## django__django-13757 (held_out)

Repository django/django; s `a8473b4d3487`, t `3f140dde51c0`; stale packet `171656254671`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_empty | empty, 0 B | not_graded_empty_patch | **unresolved** | 12 | 0 | 434.1 |
| static_stale | yes | completed_patch | patch, 1442 B | resolved | **resolved** | 16 | 0 | 47.1 |
| selective_stale | NO (fake) | completed_patch | patch, 1543 B | resolved | **resolved** | 20 | 3 | 295.5 |

## sphinx-doc__sphinx-8713 (held_out)

Repository sphinx-doc/sphinx; s `dc63eaf196d3`, t `3ed7590ed411`; stale packet `0732acb48542`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 948 B | resolved | **resolved** | 6 | 0 | 6.1 |
| static_stale | yes | completed_patch | patch, 948 B | resolved | **resolved** | 17 | 0 | 18.0 |
| selective_stale | yes | completed_patch | patch, 948 B | resolved | **resolved** | 21 | 3 | 19.9 |

Not measured in this run: full current-source rebuild; released DocAgent review-and-sync workflow; fresh-memory arms; rebuild amortisation for H=1,5,20.
