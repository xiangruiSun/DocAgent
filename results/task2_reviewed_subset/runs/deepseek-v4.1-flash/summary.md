# Paired-run report

Generated 2026-12-02T05:22:49Z from saved artifacts. Model calls made by this report: 0.

Counts and paired differences from one session per cell at a fixed seed and temperature 0. The static/selective comparison rests on the discordant pairs; the sign test is descriptive. Only issues whose evaluator controls passed are counted. Pilot issues are development runs and are excluded.

## Overview

Issues in this report: 15 (15 held-out, 0 pilot). Evaluator controls passed for 13 of the 15 held-out issues; only those are counted below.

| Arm | Issues | Resolved | Resolve rate | Unresolved patch | No patch | Not graded | Input tokens | Solve hours |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| source_only | 13 | 7 | 53.8% | 3 | 3 | 0 | 1,262,560 | 0.57 |
| static_stale | 13 | 5 | 38.5% | 4 | 4 | 0 | 1,796,117 | 0.83 |
| selective_stale | 13 | 7 | 53.8% | 2 | 4 | 0 | 1,404,422 | 0.54 |

## Primary paired success (held-out issues only)

Held-out issues: 15; controls not established: 2; complete static/selective pairs: 13; both 5, neither 6, selective only 2, static only 0, missing 0; paired difference 0.154; exact sign test on the discordant pairs p = 0.5.

### Resolved by repository

| Repository | Issues | source_only | static_stale | selective_stale |
|---|---:|---:|---:|---:|
| astropy/astropy | 1 | 1 | 1 | 1 |
| django/django | 4 | 2 | 2 | 3 |
| matplotlib/matplotlib | 1 | 1 | 1 | 1 |
| pytest-dev/pytest | 1 | 0 | 0 | 0 |
| scikit-learn/scikit-learn | 3 | 2 | 0 | 1 |
| sphinx-doc/sphinx | 2 | 1 | 1 | 1 |
| sympy/sympy | 1 | 0 | 0 | 0 |

## Issues

| Issue | Role | Stratum | Controls | source_only | static_stale | selective_stale |
|---|---|---|---|---|---|---|
| django__django-12700 | held_out |  | ok | resolved | unresolved | resolved |
| sympy__sympy-15011 | held_out |  | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-14087 | held_out |  | ok | resolved | unresolved | unresolved |
| django__django-11422 | held_out |  | ok | unresolved | resolved | resolved |
| astropy__astropy-14995 | held_out |  | ok | resolved | resolved | resolved |
| matplotlib__matplotlib-23913 | held_out |  | ok | resolved | resolved | resolved |
| psf__requests-2317 | held_out |  | NOT ok | unresolved | unresolved | unresolved |
| psf__requests-863 | held_out |  | NOT ok | unresolved | unresolved | unresolved |
| pytest-dev__pytest-5495 | held_out |  | ok | unresolved | unresolved | unresolved |
| sphinx-doc__sphinx-7686 | held_out |  | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-10949 | held_out |  | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-11040 | held_out |  | ok | resolved | unresolved | resolved |
| django__django-12589 | held_out |  | ok | unresolved | unresolved | unresolved |
| django__django-13757 | held_out |  | ok | resolved | resolved | resolved |
| sphinx-doc__sphinx-8713 | held_out |  | ok | resolved | resolved | resolved |

## django__django-12700 (held_out)

Repository django/django; s `3ca9df51c779`, t `d51c50d836c5`; stale packet `55f9b05f91ee`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 699 B | resolved | **resolved** | 8 | 0 | 10.6 |
| static_stale | yes | completed_patch | patch, 585 B | unresolved | **unresolved** | 4 | 0 | 7.2 |
| selective_stale | yes | completed_patch | patch, 699 B | resolved | **resolved** | 11 | 3 | 9.4 |

## sympy__sympy-15011 (held_out)

Repository sympy/sympy; s `888f16155784`, t `b7c5ba2bf3ff`; stale packet `c6141d248a8d`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_empty | empty, 0 B | not_graded_empty_patch | **unresolved** | 30 | 0 | 100.8 |
| static_stale | yes | completed_empty | empty, 0 B | not_graded_empty_patch | **unresolved** | 30 | 0 | 169.2 |
| selective_stale | yes | completed_empty | empty, 0 B | not_graded_empty_patch | **unresolved** | 30 | 3 | 42.1 |

## scikit-learn__scikit-learn-14087 (held_out)

Repository scikit-learn/scikit-learn; s `037ee933af48`, t `a5743ed36fbd`; stale packet `f33bf740f508`.

Environment controls: base **ok** (unresolved, 3 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 1464 B | resolved | **resolved** | 28 | 0 | 182.5 |
| static_stale | yes | completed_patch | patch, 730 B | unresolved | **unresolved** | 7 | 0 | 11.6 |
| selective_stale | yes | completed_patch | patch, 730 B | unresolved | **unresolved** | 13 | 3 | 36.0 |

## django__django-11422 (held_out)

Repository django/django; s `682cdf6cab8c`, t `df46b329e090`; stale packet `5527b241ae9b`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 774 B | unresolved | **unresolved** | 7 | 0 | 27.3 |
| static_stale | yes | completed_patch | patch, 1127 B | resolved | **resolved** | 12 | 0 | 29.3 |
| selective_stale | yes | completed_patch | patch, 1020 B | resolved | **resolved** | 7 | 3 | 7.3 |

## astropy__astropy-14995 (held_out)

Repository astropy/astropy; s `67f80acae14f`, t `b16c7d12ccbc`; stale packet `89f1ee6ffafb`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 641 B | resolved | **resolved** | 24 | 0 | 132.7 |
| static_stale | yes | completed_patch | patch, 641 B | resolved | **resolved** | 4 | 0 | 6.3 |
| selective_stale | yes | completed_patch | patch, 641 B | resolved | **resolved** | 9 | 3 | 34.8 |

## matplotlib__matplotlib-23913 (held_out)

Repository matplotlib/matplotlib; s `a2ddfc0c0fe9`, t `5c4595267ccd`; stale packet `d85c6c5d77d3`.

Environment controls: base **ok** (unresolved, 2 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 1251 B | resolved | **resolved** | 14 | 0 | 14.4 |
| static_stale | yes | completed_patch | patch, 1212 B | resolved | **resolved** | 27 | 0 | 47.1 |
| selective_stale | yes | completed_patch | patch, 1251 B | resolved | **resolved** | 27 | 3 | 31.2 |

## psf__requests-2317 (held_out)

Repository psf/requests; s `54541a992751`, t `091991be0da1`; stale packet `05ab52663961`.

Environment controls: base **ok** (unresolved, 3 FAIL_TO_PASS failing), reference patch **NOT ok** (unresolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 1023 B | unresolved | **unresolved** | 10 | 0 | 16.2 |
| static_stale | yes | completed_patch | patch, 831 B | unresolved | **unresolved** | 10 | 0 | 9.1 |
| selective_stale | yes | completed_patch | patch, 831 B | unresolved | **unresolved** | 11 | 3 | 10.6 |

## psf__requests-863 (held_out)

Repository psf/requests; s `6562137731f9`, t `a0df2cbb1041`; stale packet `39479a0f8b80`.

Environment controls: base **ok** (unresolved, 2 FAIL_TO_PASS failing), reference patch **NOT ok** (unresolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 505 B | unresolved | **unresolved** | 5 | 0 | 4.6 |
| static_stale | yes | completed_patch | patch, 505 B | unresolved | **unresolved** | 12 | 0 | 12.2 |
| selective_stale | yes | completed_patch | patch, 566 B | unresolved | **unresolved** | 10 | 3 | 8.2 |

## pytest-dev__pytest-5495 (held_out)

Repository pytest-dev/pytest; s `83ec0228d1fd`, t `1aefb24b37c3`; stale packet `e3d7cd2ed53c`.

Environment controls: base **ok** (unresolved, 2 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 1293 B | unresolved | **unresolved** | 7 | 0 | 16.2 |
| static_stale | yes | completed_empty | empty, 0 B | not_graded_empty_patch | **unresolved** | 18 | 0 | 531.8 |
| selective_stale | yes | completed_empty | empty, 0 B | not_graded_empty_patch | **unresolved** | 21 | 3 | 494.8 |

## sphinx-doc__sphinx-7686 (held_out)

Repository sphinx-doc/sphinx; s `8c7faed6fcbc`, t `752d3285d250`; stale packet `8b85f5080eff`.

Environment controls: base **ok** (unresolved, 2 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_empty | empty, 0 B | not_graded_empty_patch | **unresolved** | 28 | 0 | 473.8 |
| static_stale | yes | completed_empty | empty, 0 B | pending | **unresolved** | 30 | 0 | 796.7 |
| selective_stale | yes | completed_empty | empty, 0 B | not_graded_empty_patch | **unresolved** | 18 | 3 | 233.4 |

## scikit-learn__scikit-learn-10949 (held_out)

Repository scikit-learn/scikit-learn; s `5e26bf902621`, t `3b5abf76597c`; stale packet `e46249f0430e`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 1369 B | unresolved | **unresolved** | 11 | 0 | 59.7 |
| static_stale | yes | completed_patch | patch, 1059 B | unresolved | **unresolved** | 19 | 0 | 372.2 |
| selective_stale | yes | completed_patch | patch, 1393 B | unresolved | **unresolved** | 26 | 3 | 263.9 |

## scikit-learn__scikit-learn-11040 (held_out)

Repository scikit-learn/scikit-learn; s `5cf3fb70a1a4`, t `96a02f393495`; stale packet `c664140ec50c`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 1936 B | resolved | **resolved** | 23 | 0 | 28.9 |
| static_stale | yes | completed_patch | patch, 1602 B | unresolved | **unresolved** | 30 | 0 | 114.8 |
| selective_stale | yes | completed_patch | patch, 1224 B | resolved | **resolved** | 19 | 3 | 50.1 |

## django__django-12589 (held_out)

Repository django/django; s `c574bec0929c`, t `895f28f9cbed`; stale packet `d098f300fa64`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | NO (fake) | budget_exhausted | empty, 0 B | pending | **unresolved** | 23 | 0 | 533.1 |
| static_stale | yes | action_limit | empty, 0 B | not_graded_empty_patch | **unresolved** | 30 | 0 | 168.6 |
| selective_stale | yes | completed_empty | empty, 0 B | not_graded_empty_patch | **unresolved** | 30 | 3 | 85.0 |

## django__django-13757 (held_out)

Repository django/django; s `a8473b4d3487`, t `3f140dde51c0`; stale packet `171656254671`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 1442 B | resolved | **resolved** | 16 | 0 | 466.7 |
| static_stale | yes | completed_patch | patch, 1569 B | resolved | **resolved** | 18 | 0 | 701.6 |
| selective_stale | yes | completed_patch | patch, 1482 B | resolved | **resolved** | 20 | 3 | 634.9 |

## sphinx-doc__sphinx-8713 (held_out)

Repository sphinx-doc/sphinx; s `dc63eaf196d3`, t `3ed7590ed411`; stale packet `0732acb48542`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 948 B | resolved | **resolved** | 7 | 0 | 9.3 |
| static_stale | yes | completed_patch | patch, 948 B | resolved | **resolved** | 18 | 0 | 21.2 |
| selective_stale | yes | completed_patch | patch, 948 B | resolved | **resolved** | 9 | 3 | 8.3 |

Not measured in this run: full current-source rebuild; released DocAgent review-and-sync workflow; fresh-memory arms; rebuild amortisation for H=1,5,20.
