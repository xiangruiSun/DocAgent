The issue is in `src/_pytest/skipping.py` in the `pytest_runtest_makereport` hook. When `--runxfail` is used, the code hits the condition on line 273-274 which just passes without interfering, but this prevents the skip location reporting logic (lines 294-305) from executing properly.

The fix is to modify the logic so that skip location reporting still works when `--runxfail` is used. The condition should be changed to ensure that even with `--runxfail`, we still process skip location reporting for regular skip marks, not just xfail handling.

Specifically, the problem is in lines 273-274 whe