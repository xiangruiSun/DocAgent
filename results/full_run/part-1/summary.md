# Paired-run report

Generated 2026-12-01T10:19:16Z from saved artifacts. Model calls made by this report: 0.

Counts and paired differences from one session per cell at a fixed seed and temperature 0. The static/selective comparison rests on the discordant pairs; the sign test is descriptive. Only issues whose evaluator controls passed are counted. Pilot issues are development runs and are excluded.

## Overview

Issues in this report: 150 (150 held-out, 0 pilot). Evaluator controls passed for 146 of the 150 held-out issues; only those are counted below.

| Arm | Issues | Resolved | Resolve rate | Unresolved patch | No patch | Not graded | Input tokens | Solve hours |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| source_only | 146 | 39 | 26.7% | 64 | 43 | 0 | 16,619,823 | 0.75 |
| static_stale | 146 | 40 | 27.4% | 70 | 36 | 0 | 21,525,724 | 0.80 |
| selective_stale | 146 | 37 | 25.3% | 61 | 48 | 0 | 21,184,472 | 1.00 |

## Primary paired success (held-out issues only)

Held-out issues: 150; controls not established: 4; complete static/selective pairs: 146; both 35, neither 104, selective only 2, static only 5, missing 0; paired difference -0.021; exact sign test on the discordant pairs p = 0.4531.

### By stratum

The stratum is fixed at preparation from the issue text and the code change, before any solver runs.

| Stratum | Issues | Both | Neither | Selective only | Static only | Missing |
|---|---:|---:|---:|---:|---:|---:|
| named_drift_exposed | 21 | 4 | 17 | 0 | 0 | 0 |
| named_drift_not_exposed | 39 | 9 | 29 | 0 | 1 | 0 |
| no_named_drift | 86 | 22 | 58 | 2 | 4 | 0 |

### Resolved by repository

| Repository | Issues | source_only | static_stale | selective_stale |
|---|---:|---:|---:|---:|
| astropy/astropy | 3 | 0 | 1 | 1 |
| django/django | 56 | 22 | 22 | 21 |
| matplotlib/matplotlib | 12 | 1 | 2 | 2 |
| mwaskom/seaborn | 2 | 1 | 0 | 0 |
| pallets/flask | 1 | 0 | 0 | 0 |
| pydata/xarray | 3 | 2 | 1 | 1 |
| pylint-dev/pylint | 3 | 1 | 1 | 0 |
| pytest-dev/pytest | 8 | 2 | 1 | 1 |
| scikit-learn/scikit-learn | 12 | 3 | 3 | 3 |
| sphinx-doc/sphinx | 8 | 1 | 2 | 1 |
| sympy/sympy | 38 | 6 | 7 | 7 |

## Issues

| Issue | Role | Stratum | Controls | source_only | static_stale | selective_stale |
|---|---|---|---|---|---|---|
| astropy__astropy-6938 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| django__django-11019 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| matplotlib__matplotlib-23913 | held_out | named_drift_not_exposed | ok | resolved | resolved | resolved |
| psf__requests-2148 | held_out | named_drift_not_exposed | NOT ok | missing | missing | missing |
| pydata__xarray-4248 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-10297 | held_out | named_drift_not_exposed | ok | resolved | resolved | resolved |
| mwaskom__seaborn-3407 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| pallets__flask-5063 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| pylint-dev__pylint-7114 | held_out | named_drift_not_exposed | ok | resolved | resolved | unresolved |
| pytest-dev__pytest-9359 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| sphinx-doc__sphinx-8435 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-16988 | held_out | no_named_drift | ok | unresolved | unresolved | resolved |
| astropy__astropy-7746 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-13230 | held_out | no_named_drift | ok | unresolved | resolved | resolved |
| matplotlib__matplotlib-22835 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| psf__requests-2674 | held_out | no_named_drift | NOT ok | missing | missing | missing |
| pydata__xarray-5131 | held_out | named_drift_not_exposed | ok | resolved | resolved | resolved |
| scikit-learn__scikit-learn-12471 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| mwaskom__seaborn-3190 | held_out | no_named_drift | ok | resolved | unresolved | unresolved |
| pylint-dev__pylint-7228 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| pytest-dev__pytest-5413 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sphinx-doc__sphinx-10325 | held_out | no_named_drift | ok | unresolved | resolved | unresolved |
| sympy__sympy-12454 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| astropy__astropy-14995 | held_out | no_named_drift | ok | unresolved | resolved | resolved |
| django__django-16229 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| matplotlib__matplotlib-18869 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| psf__requests-2317 | held_out | named_drift_exposed | NOT ok | missing | missing | missing |
| pydata__xarray-3364 | held_out | named_drift_exposed | ok | resolved | unresolved | unresolved |
| scikit-learn__scikit-learn-13142 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| pylint-dev__pylint-7080 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| pytest-dev__pytest-5495 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sphinx-doc__sphinx-8506 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-22714 | held_out | named_drift_not_exposed | ok | resolved | unresolved | unresolved |
| django__django-15695 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| matplotlib__matplotlib-25079 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-11040 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| pytest-dev__pytest-5692 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sphinx-doc__sphinx-8282 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-24102 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-17051 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| matplotlib__matplotlib-24265 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-11281 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| pytest-dev__pytest-8365 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sphinx-doc__sphinx-7975 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-23262 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-12708 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| matplotlib__matplotlib-23476 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-15535 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| pytest-dev__pytest-7432 | held_out | named_drift_exposed | ok | resolved | unresolved | unresolved |
| sphinx-doc__sphinx-8713 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| sympy__sympy-21171 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-11797 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| matplotlib__matplotlib-23563 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-13496 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| pytest-dev__pytest-5227 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| sphinx-doc__sphinx-8627 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-13773 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-13925 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| matplotlib__matplotlib-23314 | held_out | named_drift_exposed | ok | unresolved | resolved | resolved |
| scikit-learn__scikit-learn-25638 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| pytest-dev__pytest-6116 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sphinx-doc__sphinx-8273 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-12481 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| django__django-12470 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| matplotlib__matplotlib-22711 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-13439 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| sympy__sympy-17630 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-11099 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| matplotlib__matplotlib-26011 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-25570 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-22005 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-14672 | held_out | named_drift_exposed | NOT ok | missing | missing | missing |
| matplotlib__matplotlib-25498 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-14983 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-20442 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-11583 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| matplotlib__matplotlib-23987 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-10949 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-14308 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-14997 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-20639 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-14580 | held_out | no_named_drift | ok | resolved | unresolved | resolved |
| sympy__sympy-21847 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| django__django-15388 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-18532 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| django__django-11039 | held_out | named_drift_not_exposed | ok | resolved | resolved | resolved |
| sympy__sympy-24152 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| django__django-16379 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| sympy__sympy-11897 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-16046 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| sympy__sympy-11400 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-11564 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-15346 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-15252 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-21055 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| django__django-12453 | held_out | named_drift_exposed | ok | resolved | resolved | resolved |
| sympy__sympy-12419 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-15819 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-15678 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-13658 | held_out | named_drift_not_exposed | ok | resolved | resolved | resolved |
| sympy__sympy-13177 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-13933 | held_out | no_named_drift | ok | unresolved | resolved | resolved |
| sympy__sympy-19487 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| django__django-11742 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-19007 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-15789 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| sympy__sympy-23117 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-13028 | held_out | named_drift_not_exposed | ok | resolved | resolved | resolved |
| sympy__sympy-17022 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-15061 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-14024 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-16910 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-20322 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-15320 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-20154 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| django__django-15790 | held_out | no_named_drift | ok | unresolved | resolved | unresolved |
| sympy__sympy-13480 | held_out | named_drift_not_exposed | ok | unresolved | resolved | resolved |
| django__django-14667 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-17139 | held_out | no_named_drift | ok | unresolved | resolved | unresolved |
| django__django-15996 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-18621 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-12284 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-21614 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-13033 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-21379 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| django__django-11964 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-24909 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-12915 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| sympy__sympy-11870 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| django__django-16408 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-21612 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-11422 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| django__django-16400 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-13321 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| django__django-16873 | held_out | named_drift_not_exposed | ok | resolved | resolved | resolved |
| django__django-10924 | held_out | no_named_drift | ok | resolved | unresolved | unresolved |
| django__django-11049 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| django__django-14855 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| django__django-13551 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-16139 | held_out | named_drift_exposed | ok | resolved | resolved | resolved |
| django__django-12589 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-11001 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| django__django-15814 | held_out | named_drift_not_exposed | ok | resolved | resolved | resolved |
| django__django-14608 | held_out | no_named_drift | ok | resolved | resolved | unresolved |
| django__django-13660 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-11905 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-14411 | held_out | named_drift_exposed | ok | resolved | resolved | resolved |
| django__django-11283 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-11815 | held_out | no_named_drift | ok | resolved | unresolved | unresolved |
| django__django-15202 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |

Per-arm details for 150 issues are in `per_issue.csv` and `report.json`.

Not measured in this run: full current-source rebuild; released DocAgent review-and-sync workflow; fresh-memory arms; rebuild amortisation for H=1,5,20.
