The issue is in `src/_pytest/skipping.py` in the `pytest_runtest_makereport` hook (lines 294-305). When `--runxfail` is used, the code should not modify skip location reporting for regular `@pytest.mark.skip` decorators. 

The problem occurs because lines 294-305 execute regardless of whether `--runxfail` is active, and they attempt to change the location of skip reports from where the skip exception was raised (in skipping.py) to the item definition. This interferes with normal skip reporting.

The fix is to add a condition to check if `--runxfail` is enabled before executing lines 294-305, s