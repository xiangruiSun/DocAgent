# Paired-run report

Generated 2026-12-01T23:58:11Z from saved artifacts. Model calls made by this report: 0.

Counts and paired differences from one session per cell at a fixed seed and temperature 0. The static/selective comparison rests on the discordant pairs; the sign test is descriptive. Only issues whose evaluator controls passed are counted. Pilot issues are development runs and are excluded.

## Overview

Issues in this report: 15 (15 held-out, 0 pilot). Evaluator controls passed for 13 of the 15 held-out issues; only those are counted below.

| Arm | Issues | Resolved | Resolve rate | Unresolved patch | No patch | Not graded | Input tokens | Solve hours |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| source_only | 13 | 8 | 61.5% | 5 | 0 | 0 | 704,956 | 0.25 |
| static_stale | 13 | 8 | 61.5% | 3 | 2 | 0 | 1,000,539 | 0.26 |
| selective_stale | 13 | 8 | 61.5% | 5 | 0 | 0 | 750,974 | 0.21 |

## Primary paired success (held-out issues only)

Held-out issues: 15; controls not established: 2; complete static/selective pairs: 13; both 6, neither 3, selective only 2, static only 2, missing 0; paired difference 0.0; exact sign test on the discordant pairs p = 1.0.

### Resolved by repository

| Repository | Issues | source_only | static_stale | selective_stale |
|---|---:|---:|---:|---:|
| astropy/astropy | 1 | 1 | 1 | 1 |
| django/django | 4 | 3 | 3 | 2 |
| matplotlib/matplotlib | 1 | 1 | 1 | 1 |
| pytest-dev/pytest | 1 | 1 | 0 | 1 |
| scikit-learn/scikit-learn | 3 | 1 | 1 | 1 |
| sphinx-doc/sphinx | 2 | 1 | 1 | 1 |
| sympy/sympy | 1 | 0 | 1 | 1 |

## Issues

| Issue | Role | Stratum | Controls | source_only | static_stale | selective_stale |
|---|---|---|---|---|---|---|
| django__django-12700 | held_out |  | ok | resolved | resolved | unresolved |
| sympy__sympy-15011 | held_out |  | ok | unresolved | resolved | resolved |
| scikit-learn__scikit-learn-14087 | held_out |  | ok | unresolved | unresolved | unresolved |
| django__django-11422 | held_out |  | ok | resolved | resolved | unresolved |
| astropy__astropy-14995 | held_out |  | ok | resolved | resolved | resolved |
| matplotlib__matplotlib-23913 | held_out |  | ok | resolved | resolved | resolved |
| psf__requests-2317 | held_out |  | NOT ok | unresolved | unresolved | unresolved |
| psf__requests-863 | held_out |  | NOT ok | unresolved | unresolved | unresolved |
| pytest-dev__pytest-5495 | held_out |  | ok | resolved | unresolved | resolved |
| sphinx-doc__sphinx-7686 | held_out |  | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-10949 | held_out |  | ok | resolved | resolved | resolved |
| scikit-learn__scikit-learn-11040 | held_out |  | ok | unresolved | unresolved | unresolved |
| django__django-12589 | held_out |  | ok | unresolved | unresolved | resolved |
| django__django-13757 | held_out |  | ok | resolved | resolved | resolved |
| sphinx-doc__sphinx-8713 | held_out |  | ok | resolved | resolved | resolved |

## django__django-12700 (held_out)

Repository django/django; s `3ca9df51c779`, t `d51c50d836c5`; stale packet `55f9b05f91ee`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 951 B | resolved | **resolved** | 4 | 0 | 20.4 |
| static_stale | yes | completed_patch | patch, 1024 B | resolved | **resolved** | 6 | 0 | 18.8 |
| selective_stale | yes | completed_patch | patch, 909 B | unresolved | **unresolved** | 7 | 3 | 19.4 |

## sympy__sympy-15011 (held_out)

Repository sympy/sympy; s `888f16155784`, t `b7c5ba2bf3ff`; stale packet `c6141d248a8d`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 642 B | unresolved | **unresolved** | 4 | 0 | 22.7 |
| static_stale | yes | completed_patch | patch, 1084 B | resolved | **resolved** | 11 | 0 | 44.7 |
| selective_stale | yes | completed_patch | patch, 1246 B | resolved | **resolved** | 13 | 3 | 38.7 |

## scikit-learn__scikit-learn-14087 (held_out)

Repository scikit-learn/scikit-learn; s `037ee933af48`, t `a5743ed36fbd`; stale packet `f33bf740f508`.

Environment controls: base **ok** (unresolved, 3 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 730 B | unresolved | **unresolved** | 14 | 0 | 111.5 |
| static_stale | yes | completed_patch | patch, 730 B | unresolved | **unresolved** | 6 | 0 | 21.8 |
| selective_stale | yes | completed_patch | patch, 730 B | unresolved | **unresolved** | 9 | 3 | 26.2 |

## django__django-11422 (held_out)

Repository django/django; s `682cdf6cab8c`, t `df46b329e090`; stale packet `5527b241ae9b`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 1101 B | resolved | **resolved** | 4 | 0 | 16.4 |
| static_stale | yes | completed_patch | patch, 1163 B | resolved | **resolved** | 4 | 0 | 17.5 |
| selective_stale | yes | completed_patch | patch, 1314 B | unresolved | **unresolved** | 7 | 3 | 19.3 |

## astropy__astropy-14995 (held_out)

Repository astropy/astropy; s `67f80acae14f`, t `b16c7d12ccbc`; stale packet `89f1ee6ffafb`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 641 B | resolved | **resolved** | 4 | 0 | 19.3 |
| static_stale | yes | completed_patch | patch, 641 B | resolved | **resolved** | 4 | 0 | 15.3 |
| selective_stale | yes | completed_patch | patch, 641 B | resolved | **resolved** | 8 | 3 | 18.0 |

## matplotlib__matplotlib-23913 (held_out)

Repository matplotlib/matplotlib; s `a2ddfc0c0fe9`, t `5c4595267ccd`; stale packet `d85c6c5d77d3`.

Environment controls: base **ok** (unresolved, 2 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 1231 B | resolved | **resolved** | 16 | 0 | 38.0 |
| static_stale | yes | completed_patch | patch, 1276 B | resolved | **resolved** | 17 | 0 | 37.7 |
| selective_stale | yes | completed_patch | patch, 1075 B | resolved | **resolved** | 12 | 3 | 26.6 |

## psf__requests-2317 (held_out)

Repository psf/requests; s `54541a992751`, t `091991be0da1`; stale packet `05ab52663961`.

Environment controls: base **ok** (unresolved, 2 FAIL_TO_PASS failing), reference patch **NOT ok** (unresolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 1361 B | unresolved | **unresolved** | 11 | 0 | 23.5 |
| static_stale | yes | completed_patch | patch, 831 B | unresolved | **unresolved** | 10 | 0 | 24.7 |
| selective_stale | yes | completed_patch | patch, 831 B | unresolved | **unresolved** | 11 | 3 | 16.6 |

## psf__requests-863 (held_out)

Repository psf/requests; s `6562137731f9`, t `a0df2cbb1041`; stale packet `39479a0f8b80`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **NOT ok** (unresolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 551 B | unresolved | **unresolved** | 5 | 0 | 18.6 |
| static_stale | yes | completed_patch | patch, 562 B | unresolved | **unresolved** | 7 | 0 | 21.0 |
| selective_stale | yes | completed_patch | patch, 551 B | unresolved | **unresolved** | 9 | 3 | 16.0 |

## pytest-dev__pytest-5495 (held_out)

Repository pytest-dev/pytest; s `83ec0228d1fd`, t `1aefb24b37c3`; stale packet `e3d7cd2ed53c`.

Environment controls: base **ok** (unresolved, 2 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 1590 B | resolved | **resolved** | 6 | 0 | 37.4 |
| static_stale | yes | completed_patch | patch, 325 B | unresolved | **unresolved** | 6 | 0 | 23.2 |
| selective_stale | yes | completed_patch | patch, 2006 B | resolved | **resolved** | 9 | 3 | 32.9 |

## sphinx-doc__sphinx-7686 (held_out)

Repository sphinx-doc/sphinx; s `8c7faed6fcbc`, t `752d3285d250`; stale packet `8b85f5080eff`.

Environment controls: base **ok** (unresolved, 2 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 2005 B | unresolved | **unresolved** | 8 | 0 | 69.0 |
| static_stale | yes | completed_empty | empty, 0 B | not_graded_empty_patch | **unresolved** | 16 | 0 | 423.1 |
| selective_stale | yes | completed_patch | patch, 2005 B | unresolved | **unresolved** | 12 | 3 | 39.1 |

## scikit-learn__scikit-learn-10949 (held_out)

Repository scikit-learn/scikit-learn; s `5e26bf902621`, t `3b5abf76597c`; stale packet `e46249f0430e`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 1707 B | resolved | **resolved** | 15 | 0 | 184.4 |
| static_stale | yes | completed_patch | patch, 1554 B | resolved | **resolved** | 11 | 0 | 84.5 |
| selective_stale | yes | completed_patch | patch, 1430 B | resolved | **resolved** | 11 | 3 | 54.7 |

## scikit-learn__scikit-learn-11040 (held_out)

Repository scikit-learn/scikit-learn; s `5cf3fb70a1a4`, t `96a02f393495`; stale packet `c664140ec50c`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 1100 B | unresolved | **unresolved** | 9 | 0 | 31.8 |
| static_stale | yes | completed_patch | patch, 1224 B | unresolved | **unresolved** | 6 | 0 | 26.3 |
| selective_stale | yes | completed_patch | patch, 1100 B | unresolved | **unresolved** | 8 | 3 | 19.1 |

## django__django-12589 (held_out)

Repository django/django; s `c574bec0929c`, t `895f28f9cbed`; stale packet `d098f300fa64`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 524 B | unresolved | **unresolved** | 15 | 0 | 63.0 |
| static_stale | yes | completed_empty | empty, 0 B | not_graded_empty_patch | **unresolved** | 30 | 0 | 147.9 |
| selective_stale | yes | completed_patch | patch, 1208 B | resolved | **resolved** | 30 | 3 | 309.2 |

## django__django-13757 (held_out)

Repository django/django; s `a8473b4d3487`, t `3f140dde51c0`; stale packet `171656254671`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 1628 B | resolved | **resolved** | 17 | 0 | 209.0 |
| static_stale | yes | completed_patch | patch, 1493 B | resolved | **resolved** | 6 | 0 | 63.9 |
| selective_stale | yes | completed_patch | patch, 1493 B | resolved | **resolved** | 16 | 3 | 122.9 |

## sphinx-doc__sphinx-8713 (held_out)

Repository sphinx-doc/sphinx; s `dc63eaf196d3`, t `3ed7590ed411`; stale packet `0732acb48542`.

Environment controls: base **ok** (unresolved, 1 FAIL_TO_PASS failing), reference patch **ok** (resolved).

| Arm | Live | Terminal state | Patch | Official grade | Outcome | Actions | Checks | Solve s |
|---|---|---|---|---|---|---:|---:|---:|
| source_only | yes | completed_patch | patch, 948 B | resolved | **resolved** | 26 | 0 | 88.1 |
| static_stale | yes | completed_patch | patch, 948 B | resolved | **resolved** | 5 | 0 | 24.8 |
| selective_stale | yes | completed_patch | patch, 948 B | resolved | **resolved** | 12 | 3 | 33.7 |

Not measured in this run: full current-source rebuild; released DocAgent review-and-sync workflow; fresh-memory arms; rebuild amortisation for H=1,5,20.
