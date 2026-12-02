# Paired-run report

Generated 2026-12-02T14:14:31Z from saved artifacts. Model calls made by this report: 0.

Counts and paired differences from one session per cell at a fixed seed and temperature 0. The static/selective comparison rests on the discordant pairs; the sign test is descriptive. Only issues whose evaluator controls passed are counted. Pilot issues are development runs and are excluded.

Combined from 2 reports: shard 1/2 with 150 issues (manifest `601476958e62`); shard 2/2 with 150 issues (manifest `d1346e651809`).

## Are the parts comparable?

**No: at least one check failed. Read the rows marked NO before using the combined counts.**

| Check | Passed | Detail |
|---|---|---|
| study setting: dataset | yes | same in every report |
| study setting: limits | yes | same in every report |
| study setting: planner | yes | same in every report |
| study setting: checker | yes | same in every report |
| study setting: packet | yes | same in every report |
| study setting: min_age_days | yes | same in every report |
| study setting: seed | yes | same in every report |
| official harness revision | yes | same in every report |
| memory builder, checker and released helper | NO | differs: {"builder": "memory-builder-1", "checker": "experimental-claim-checker-1", "helper_sha256": "8524ac4a280b0b82ca2afe722321522c0ed3793dce6e462135a3dde0263432f5"} | {"builder": "memory-builder-1", "checker": "experimental-claim-checker-1", "helper_sha256": "a612294a35f5fe75026863e1c6c0928b916d402089aaba48e044ec30f747dac2"} |
| solver model (name / quantization / size) | yes | same in every report |
| shards cover the whole split exactly once | yes | shard 1/2 with 150 of 150 issues prepared, 2/2 with 150 of 150 issues prepared |
| shard split (ids hash of every shard) | yes | same in every report |
| no shard was cut short with --limit | yes | all shards were prepared in full |
| every recorded session was a live model call | yes | all live |

## Overview

Issues in this report: 300 (300 held-out, 0 pilot). Evaluator controls passed for 293 of the 300 held-out issues; only those are counted below.

| Arm | Issues | Resolved | Resolve rate | Unresolved patch | No patch | Not graded | Input tokens | Solve hours |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| source_only | 293 | 79 | 27.0% | 121 | 92 | 1 | 31,843,123 | 1.99 |
| static_stale | 293 | 78 | 26.6% | 131 | 83 | 1 | 41,641,471 | 1.93 |
| selective_stale | 293 | 81 | 27.6% | 124 | 87 | 1 | 42,393,682 | 2.16 |

## Primary paired success (held-out issues only)

Held-out issues: 300; controls not established: 7; complete static/selective pairs: 292; both 68, neither 201, selective only 13, static only 10, missing 1; paired difference 0.01; exact sign test on the discordant pairs p = 0.6776.

### By stratum

The stratum is fixed at preparation from the issue text and the code change, before any solver runs.

| Stratum | Issues | Both | Neither | Selective only | Static only | Missing |
|---|---:|---:|---:|---:|---:|---:|
| named_drift_exposed | 45 | 10 | 33 | 2 | 0 | 0 |
| named_drift_not_exposed | 68 | 15 | 50 | 1 | 2 | 0 |
| no_named_drift | 180 | 43 | 118 | 10 | 8 | 1 |

### Resolved by repository

| Repository | Issues | source_only | static_stale | selective_stale |
|---|---:|---:|---:|---:|
| astropy/astropy | 6 | 0 | 1 | 1 |
| django/django | 113 | 47 | 43 | 46 |
| matplotlib/matplotlib | 23 | 4 | 6 | 8 |
| mwaskom/seaborn | 4 | 2 | 1 | 1 |
| pallets/flask | 3 | 0 | 0 | 0 |
| psf/requests | 1 | 0 | 0 | 0 |
| pydata/xarray | 5 | 2 | 1 | 1 |
| pylint-dev/pylint | 6 | 1 | 1 | 0 |
| pytest-dev/pytest | 16 | 4 | 3 | 3 |
| scikit-learn/scikit-learn | 23 | 7 | 5 | 6 |
| sphinx-doc/sphinx | 16 | 4 | 4 | 3 |
| sympy/sympy | 77 | 8 | 13 | 12 |

## Issues

| Issue | Role | Stratum | Controls | source_only | static_stale | selective_stale |
|---|---|---|---|---|---|---|
| astropy__astropy-12907 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| astropy__astropy-14182 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| astropy__astropy-14365 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| astropy__astropy-14995 | held_out | no_named_drift | ok | unresolved | resolved | resolved |
| astropy__astropy-6938 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| astropy__astropy-7746 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-10914 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| django__django-10924 | held_out | no_named_drift | ok | resolved | unresolved | unresolved |
| django__django-11001 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| django__django-11019 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-11039 | held_out | named_drift_not_exposed | ok | resolved | resolved | resolved |
| django__django-11049 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| django__django-11099 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| django__django-11133 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| django__django-11179 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| django__django-11283 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-11422 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| django__django-11564 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-11583 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| django__django-11620 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| django__django-11630 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-11742 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-11797 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| django__django-11815 | held_out | no_named_drift | ok | resolved | unresolved | unresolved |
| django__django-11848 | held_out | named_drift_exposed | ok | unresolved | unresolved | resolved |
| django__django-11905 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-11910 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-11964 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-11999 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| django__django-12113 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| django__django-12125 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-12184 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-12284 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-12286 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| django__django-12308 | held_out | named_drift_not_exposed | ok | resolved | unresolved | resolved |
| django__django-12453 | held_out | named_drift_exposed | ok | resolved | resolved | resolved |
| django__django-12470 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-12497 | held_out | no_named_drift | ok | resolved | resolved | unresolved |
| django__django-12589 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-12700 | held_out | no_named_drift | ok | resolved | unresolved | resolved |
| django__django-12708 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-12747 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-12856 | held_out | no_named_drift | ok | resolved | unresolved | unresolved |
| django__django-12908 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-12915 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| django__django-12983 | held_out | no_named_drift | ok | unresolved | unresolved | resolved |
| django__django-13028 | held_out | named_drift_not_exposed | ok | resolved | resolved | resolved |
| django__django-13033 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-13158 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| django__django-13220 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-13230 | held_out | no_named_drift | ok | unresolved | resolved | resolved |
| django__django-13265 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-13315 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-13321 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| django__django-13401 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| django__django-13447 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| django__django-13448 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-13551 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-13590 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-13658 | held_out | named_drift_not_exposed | ok | resolved | resolved | resolved |
| django__django-13660 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-13710 | held_out | no_named_drift | ok | unresolved | resolved | resolved |
| django__django-13757 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-13768 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-13925 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-13933 | held_out | no_named_drift | ok | unresolved | resolved | resolved |
| django__django-13964 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-14016 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-14017 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-14155 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-14238 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| django__django-14382 | held_out | no_named_drift | ok | unresolved | resolved | resolved |
| django__django-14411 | held_out | named_drift_exposed | ok | resolved | resolved | resolved |
| django__django-14534 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-14580 | held_out | no_named_drift | ok | resolved | unresolved | resolved |
| django__django-14608 | held_out | no_named_drift | ok | resolved | resolved | unresolved |
| django__django-14667 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| django__django-14672 | held_out | named_drift_exposed | NOT ok | missing | missing | missing |
| django__django-14730 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-14752 | held_out | named_drift_not_exposed | ok | resolved | resolved | resolved |
| django__django-14787 | held_out | no_named_drift | ok | resolved | resolved | unresolved |
| django__django-14855 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| django__django-14915 | held_out | named_drift_not_exposed | ok | resolved | resolved | resolved |
| django__django-14997 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-14999 | held_out | no_named_drift | ok | resolved | unresolved | resolved |
| django__django-15061 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-15202 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-15213 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-15252 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-15320 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-15347 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| django__django-15388 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-15400 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-15498 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-15695 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-15738 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| django__django-15781 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-15789 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| django__django-15790 | held_out | no_named_drift | ok | unresolved | resolved | unresolved |
| django__django-15814 | held_out | named_drift_not_exposed | ok | resolved | resolved | resolved |
| django__django-15819 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-15851 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| django__django-15902 | held_out | named_drift_exposed | ok | resolved | resolved | resolved |
| django__django-15996 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| django__django-16041 | held_out | no_named_drift | ok | resolved | unresolved | resolved |
| django__django-16046 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| django__django-16139 | held_out | named_drift_exposed | ok | resolved | resolved | resolved |
| django__django-16229 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-16255 | held_out | named_drift_not_exposed | ok | resolved | resolved | resolved |
| django__django-16379 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| django__django-16400 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-16408 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-16527 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| django__django-16595 | held_out | named_drift_not_exposed | ok | resolved | resolved | resolved |
| django__django-16816 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| django__django-16820 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-16873 | held_out | named_drift_not_exposed | ok | resolved | resolved | resolved |
| django__django-16910 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| django__django-17051 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| django__django-17087 | held_out | no_named_drift | ok | resolved | unresolved | unresolved |
| matplotlib__matplotlib-18869 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| matplotlib__matplotlib-22711 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| matplotlib__matplotlib-22835 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| matplotlib__matplotlib-23299 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| matplotlib__matplotlib-23314 | held_out | named_drift_exposed | ok | unresolved | resolved | resolved |
| matplotlib__matplotlib-23476 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| matplotlib__matplotlib-23562 | held_out | named_drift_not_exposed | ok | resolved | resolved | resolved |
| matplotlib__matplotlib-23563 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| matplotlib__matplotlib-23913 | held_out | named_drift_not_exposed | ok | resolved | resolved | resolved |
| matplotlib__matplotlib-23964 | held_out | named_drift_not_exposed | ok | resolved | resolved | resolved |
| matplotlib__matplotlib-23987 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| matplotlib__matplotlib-24149 | held_out | named_drift_exposed | ok | resolved | resolved | resolved |
| matplotlib__matplotlib-24265 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| matplotlib__matplotlib-24334 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| matplotlib__matplotlib-24970 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| matplotlib__matplotlib-25079 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| matplotlib__matplotlib-25311 | held_out | no_named_drift | ok | unresolved | unresolved | resolved |
| matplotlib__matplotlib-25332 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| matplotlib__matplotlib-25433 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| matplotlib__matplotlib-25442 | held_out | named_drift_exposed | ok | unresolved | unresolved | resolved |
| matplotlib__matplotlib-25498 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| matplotlib__matplotlib-26011 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| matplotlib__matplotlib-26020 | held_out | named_drift_exposed | ok | unresolved | resolved | resolved |
| mwaskom__seaborn-2848 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| mwaskom__seaborn-3010 | held_out | named_drift_exposed | ok | resolved | resolved | resolved |
| mwaskom__seaborn-3190 | held_out | no_named_drift | ok | resolved | unresolved | unresolved |
| mwaskom__seaborn-3407 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| pallets__flask-4045 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| pallets__flask-4992 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| pallets__flask-5063 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| psf__requests-1963 | held_out | no_named_drift | NOT ok | missing | missing | missing |
| psf__requests-2148 | held_out | named_drift_not_exposed | NOT ok | missing | missing | missing |
| psf__requests-2317 | held_out | named_drift_exposed | NOT ok | missing | missing | missing |
| psf__requests-2674 | held_out | no_named_drift | NOT ok | missing | missing | missing |
| psf__requests-3362 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| psf__requests-863 | held_out | no_named_drift | NOT ok | missing | missing | missing |
| pydata__xarray-3364 | held_out | named_drift_exposed | ok | resolved | unresolved | unresolved |
| pydata__xarray-4094 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| pydata__xarray-4248 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| pydata__xarray-4493 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| pydata__xarray-5131 | held_out | named_drift_not_exposed | ok | resolved | resolved | resolved |
| pylint-dev__pylint-5859 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| pylint-dev__pylint-6506 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| pylint-dev__pylint-7080 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| pylint-dev__pylint-7114 | held_out | named_drift_not_exposed | ok | resolved | resolved | unresolved |
| pylint-dev__pylint-7228 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| pylint-dev__pylint-7993 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| pytest-dev__pytest-11143 | held_out | named_drift_exposed | ok | resolved | resolved | resolved |
| pytest-dev__pytest-11148 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| pytest-dev__pytest-5103 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| pytest-dev__pytest-5221 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| pytest-dev__pytest-5227 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| pytest-dev__pytest-5413 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| pytest-dev__pytest-5495 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| pytest-dev__pytest-5692 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| pytest-dev__pytest-6116 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| pytest-dev__pytest-7168 | held_out | named_drift_not_exposed | NOT ok | missing | missing | missing |
| pytest-dev__pytest-7220 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| pytest-dev__pytest-7373 | held_out | named_drift_exposed | ok | resolved | resolved | resolved |
| pytest-dev__pytest-7432 | held_out | named_drift_exposed | ok | resolved | unresolved | unresolved |
| pytest-dev__pytest-7490 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| pytest-dev__pytest-8365 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| pytest-dev__pytest-8906 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| pytest-dev__pytest-9359 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-10297 | held_out | named_drift_not_exposed | ok | resolved | resolved | resolved |
| scikit-learn__scikit-learn-10508 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-10949 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-11040 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-11281 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-12471 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-13142 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-13241 | held_out | no_named_drift | ok | resolved | unresolved | resolved |
| scikit-learn__scikit-learn-13439 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| scikit-learn__scikit-learn-13496 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-13497 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-13584 | held_out | no_named_drift | ok | resolved | unresolved | resolved |
| scikit-learn__scikit-learn-13779 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-14087 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-14092 | held_out | no_named_drift | ok | unresolved | resolved | unresolved |
| scikit-learn__scikit-learn-14894 | held_out | no_named_drift | ok | resolved | unresolved | unresolved |
| scikit-learn__scikit-learn-14983 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-15512 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| scikit-learn__scikit-learn-15535 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| scikit-learn__scikit-learn-25500 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-25570 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-25638 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| scikit-learn__scikit-learn-25747 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sphinx-doc__sphinx-10325 | held_out | no_named_drift | ok | unresolved | resolved | unresolved |
| sphinx-doc__sphinx-10451 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| sphinx-doc__sphinx-11445 | held_out | no_named_drift | ok | resolved | unresolved | unresolved |
| sphinx-doc__sphinx-7686 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sphinx-doc__sphinx-7738 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| sphinx-doc__sphinx-7975 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sphinx-doc__sphinx-8273 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sphinx-doc__sphinx-8282 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sphinx-doc__sphinx-8435 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sphinx-doc__sphinx-8474 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sphinx-doc__sphinx-8506 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sphinx-doc__sphinx-8595 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| sphinx-doc__sphinx-8627 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sphinx-doc__sphinx-8713 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| sphinx-doc__sphinx-8721 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| sphinx-doc__sphinx-8801 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-11400 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-11870 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-11897 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-12171 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-12236 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-12419 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-12454 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-12481 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| sympy__sympy-13031 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-13043 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-13146 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-13177 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-13437 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-13471 | held_out | no_named_drift | ok | resolved | unresolved | resolved |
| sympy__sympy-13480 | held_out | named_drift_not_exposed | ok | unresolved | resolved | resolved |
| sympy__sympy-13647 | held_out | no_named_drift | ok | unresolved | resolved | resolved |
| sympy__sympy-13773 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-13895 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-13915 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-13971 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-14024 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-14308 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-14317 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-14396 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-14774 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| sympy__sympy-14817 | held_out | named_drift_not_exposed | ok | unresolved | resolved | unresolved |
| sympy__sympy-15011 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-15308 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-15345 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-15346 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-15609 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-15678 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-16106 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-16281 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-16503 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-16792 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-16988 | held_out | no_named_drift | ok | unresolved | unresolved | resolved |
| sympy__sympy-17022 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-17139 | held_out | no_named_drift | ok | unresolved | resolved | unresolved |
| sympy__sympy-17630 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-17655 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-18057 | held_out | no_named_drift | ok | ungraded | ungraded | ungraded |
| sympy__sympy-18087 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-18189 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-18199 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-18532 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-18621 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-18698 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-18835 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-19007 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-19254 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-19487 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-20049 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-20154 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| sympy__sympy-20212 | held_out | no_named_drift | ok | unresolved | resolved | unresolved |
| sympy__sympy-20322 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-20442 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-20590 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-20639 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-21055 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| sympy__sympy-21171 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-21379 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-21612 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-21614 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-21627 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-21847 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| sympy__sympy-22005 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-22714 | held_out | named_drift_not_exposed | ok | resolved | unresolved | unresolved |
| sympy__sympy-22840 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-23117 | held_out | named_drift_not_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-23191 | held_out | named_drift_exposed | ok | unresolved | unresolved | unresolved |
| sympy__sympy-23262 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-24066 | held_out | no_named_drift | ok | unresolved | resolved | resolved |
| sympy__sympy-24102 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |
| sympy__sympy-24152 | held_out | no_named_drift | ok | resolved | resolved | resolved |
| sympy__sympy-24213 | held_out | no_named_drift | ok | unresolved | resolved | resolved |
| sympy__sympy-24909 | held_out | no_named_drift | ok | unresolved | unresolved | unresolved |

Per-arm details for 300 issues are in `per_issue.csv` and `report.json`.

Not measured in this run: full current-source rebuild; released DocAgent review-and-sync workflow; fresh-memory arms; rebuild amortisation for H=1,5,20.
