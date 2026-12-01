# Paired-run report

Generated 2026-12-01T14:32:16Z from saved artifacts. Model calls made by this report: 0.

Counts and paired differences from one session per cell at a fixed seed and temperature 0. The static/selective comparison rests on the discordant pairs; the sign test is descriptive. Only issues whose evaluator controls passed are counted. Pilot issues are development runs and are excluded.

## Overview

Issues in this report: 150 (150 held-out, 0 pilot). Evaluator controls passed for 147 of the 150 held-out issues; only those are counted below.

| Arm | Issues | Resolved | Resolve rate | Unresolved patch | No patch | Not graded | Input tokens | Solve hours |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| source_only | 147 | 40 | 27.2% | 57 | 49 | 1 | 15,223,300 | 1.24 |
| static_stale | 147 | 38 | 25.9% | 61 | 47 | 1 | 20,115,747 | 1.12 |
| selective_stale | 147 | 44 | 29.9% | 63 | 39 | 1 | 21,209,210 | 1.16 |

## Primary paired success (held-out issues only)

Held-out issues: 150; controls not established: 3; complete static/selective pairs: 146; both 33, neither 97, selective only 11, static only 5, missing 1; paired difference 0.041; exact sign test on the discordant pairs p = 0.2101.

### By stratum

The stratum is fixed at preparation from the issue text and the code change, before any solver runs.

| Stratum | Issues | Both | Neither | Selective only | Static only | Missing |
|---|---:|---:|---:|---:|---:|---:|
| named_drift_exposed | 24 | 6 | 16 | 2 | 0 | 0 |
| named_drift_not_exposed | 29 | 6 | 21 | 1 | 1 | 0 |
| no_named_drift | 94 | 21 | 60 | 8 | 4 | 1 |

### Resolved by repository

| Repository | Issues | source_only | static_stale | selective_stale |
|---|---:|---:|---:|---:|
| astropy/astropy | 3 | 0 | 0 | 0 |
| django/django | 57 | 25 | 21 | 25 |
| matplotlib/matplotlib | 11 | 3 | 4 | 6 |
| mwaskom/seaborn | 2 | 1 | 1 | 1 |
| pallets/flask | 2 | 0 | 0 | 0 |
| psf/requests | 1 | 0 | 0 | 0 |
| pydata/xarray | 2 | 0 | 0 | 0 |
| pylint-dev/pylint | 3 | 0 | 0 | 0 |
| pytest-dev/pytest | 8 | 2 | 2 | 2 |
| scikit-learn/scikit-learn | 11 | 4 | 2 | 3 |
| sphinx-doc/sphinx | 8 | 3 | 2 | 2 |
| sympy/sympy | 39 | 2 | 6 | 5 |

## Issues

| Issue | Role | Stratum | Controls | source_only | static_stale | selective_stale |
|---|---|---|---|---|---|---|
| mwaskom__seaborn-3010 | held_out | named_drift_exposed | ok | resolved | resolved | resolved |
| pallets__flask-4045 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| pylint-dev__pylint-7993 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| pytest-dev__pytest-7490 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| sphinx-doc__sphinx-7738 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-13471 | held_out | no_named_drift | ok | resolved | unresolved | resolved |
| astropy__astropy-14182 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-13401 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| matplotlib__matplotlib-25332 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| psf__requests-863 | held_out | no_named_drift | NOT ok | missing | missing | missing |
| pydata__xarray-4493 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-13584 | held_out | no_named_drift | ok | resolved | unresolved | resolved |
| mwaskom__seaborn-2848 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| pallets__flask-4992 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| pylint-dev__pylint-5859 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| pytest-dev__pytest-11143 | held_out | named_drift_exposed | ok | resolved | resolved | resolved |
| sphinx-doc__sphinx-11445 | held_out | no_named_drift | ok | resolved | unresolved | unresolved |
| sympy__sympy-17655 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| astropy__astropy-14365 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-13768 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| matplotlib__matplotlib-24970 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| psf__requests-1963 | held_out | no_named_drift | NOT ok | missing | missing | missing |
| pydata__xarray-4094 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-13497 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| pylint-dev__pylint-6506 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| pytest-dev__pytest-8906 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sphinx-doc__sphinx-10451 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-13437 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| astropy__astropy-12907 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-14155 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| matplotlib__matplotlib-25442 | held_out | named_drift_exposed | ok | unresolved | unresolved | resolved |
| psf__requests-3362 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-25747 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| pytest-dev__pytest-7373 | held_out | named_drift_exposed | ok | resolved | resolved | resolved |
| sphinx-doc__sphinx-7686 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-18057 | held_out | no_named_drift | ok | ungraded | ungraded | ungraded |
| django__django-15738 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| matplotlib__matplotlib-24149 | held_out | named_drift_exposed | ok | resolved | resolved | resolved |
| scikit-learn__scikit-learn-10508 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| pytest-dev__pytest-5103 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sphinx-doc__sphinx-8721 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| sympy__sympy-22840 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-11848 | held_out | named_drift_exposed | ok | unresolved | unresolved | resolved |
| matplotlib__matplotlib-23562 | held_out | named_drift_not_exposed | ok | resolved | resolved | resolved |
| scikit-learn__scikit-learn-14894 | held_out | no_named_drift | ok | resolved | unresolved | unresolved |
| pytest-dev__pytest-11148 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| sphinx-doc__sphinx-8595 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| sympy__sympy-13915 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-16041 | held_out | no_named_drift | ok | resolved | unresolved | resolved |
| matplotlib__matplotlib-25433 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-13241 | held_out | no_named_drift | ok | resolved | unresolved | resolved |
| pytest-dev__pytest-5221 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| sphinx-doc__sphinx-8801 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-16106 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| django__django-11179 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| matplotlib__matplotlib-26020 | held_out | named_drift_exposed | ok | unresolved | resolved | resolved |
| scikit-learn__scikit-learn-14092 | held_out | no_named_drift | ok | unresolved | resolved | unresolved |
| pytest-dev__pytest-7168 | held_out | named_drift_not_exposed | NOT ok | missing | missing | missing |
| sphinx-doc__sphinx-8474 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-23191 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| django__django-11999 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| matplotlib__matplotlib-24334 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-15512 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| pytest-dev__pytest-7220 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-12236 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-12856 | held_out | no_named_drift | ok | resolved | unresolved | unresolved |
| matplotlib__matplotlib-23964 | held_out | named_drift_not_exposed | ok | resolved | resolved | resolved |
| scikit-learn__scikit-learn-13779 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-13895 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-13447 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| matplotlib__matplotlib-23299 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-25500 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-13031 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-13757 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| matplotlib__matplotlib-25311 | held_out | no_named_drift | ok | unresolved | unresolved | resolved |
| scikit-learn__scikit-learn-14087 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-24066 | held_out | no_named_drift | ok | unresolved | resolved | resolved |
| django__django-15400 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-13043 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-15498 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-20212 | held_out | no_named_drift | ok | unresolved | resolved | unresolved |
| django__django-12184 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-16281 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| django__django-14238 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| sympy__sympy-14317 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-13710 | held_out | no_named_drift | ok | unresolved | resolved | resolved |
| sympy__sympy-18199 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| django__django-10914 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| sympy__sympy-14396 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-12908 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-16503 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-16820 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-14817 | held_out | named_drift_not_exposed | ok | unresolved | resolved | unresolved |
| django__django-13220 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-13971 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-14752 | held_out | named_drift_not_exposed | ok | resolved | resolved | resolved |
| sympy__sympy-20590 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-13315 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-18835 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-11630 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-15609 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| django__django-15347 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| sympy__sympy-15345 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-15213 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-18189 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-13964 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-13146 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-15902 | held_out | named_drift_exposed | ok | resolved | resolved | resolved |
| sympy__sympy-21627 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-12308 | held_out | named_drift_not_exposed | ok | resolved | unresolved | resolved |
| sympy__sympy-12171 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-11620 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| sympy__sympy-18087 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-17087 | held_out | no_named_drift | ok | resolved | unresolved | unresolved |
| sympy__sympy-18698 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-12983 | held_out | no_named_drift | ok | unresolved | unresolved | resolved |
| sympy__sympy-24213 | held_out | no_named_drift | ok | unresolved | resolved | resolved |
| django__django-15851 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| sympy__sympy-16792 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| django__django-13265 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-14774 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| django__django-14382 | held_out | no_named_drift | ok | unresolved | resolved | resolved |
| sympy__sympy-20049 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-12125 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-15308 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-12497 | held_out | no_named_drift | ok | resolved | resolved | unresolved |
| sympy__sympy-19254 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-14017 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-13647 | held_out | no_named_drift | ok | unresolved | resolved | resolved |
| django__django-11133 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| sympy__sympy-15011 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| django__django-11910 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-12286 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| django__django-12747 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-14534 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-13158 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| django__django-13448 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-14787 | held_out | no_named_drift | ok | resolved | resolved | unresolved |
| django__django-14730 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-12113 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| django__django-12700 | held_out | no_named_drift | ok | resolved | unresolved | resolved |
| django__django-16595 | held_out | named_drift_not_exposed | ok | resolved | resolved | resolved |
| django__django-15781 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-14915 | held_out | named_drift_not_exposed | ok | resolved | resolved | resolved |
| django__django-14016 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-16255 | held_out | named_drift_not_exposed | ok | resolved | resolved | resolved |
| django__django-14999 | held_out | no_named_drift | ok | resolved | unresolved | resolved |
| django__django-16527 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| django__django-16816 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-13590 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |

Per-arm details for 150 issues are in `per_issue.csv` and `report.json`.

Not measured in this run: full current-source rebuild; released DocAgent review-and-sync workflow; fresh-memory arms; rebuild amortisation for H=1,5,20.
