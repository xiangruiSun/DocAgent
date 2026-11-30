# Repository memory packet

Recorded at revision 1d466d0aa7ae. The repository may have changed since.

## 1. docs/memory/src/_pytest/python.part02.md

router: score=83.858, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/python.py)
source: `src/_pytest/python.py`

- [K00941] signature `_pytest.python.PyCollector._matches_prefix_or_glob_option(self, option_name, name)`
- [K00942] signature `_pytest.python.PyCollector.collect(self)`
- [K00943] signature `_pytest.python.PyCollector._makeitem(self, name, obj)`
- [K00944] signature `_pytest.python.PyCollector._genfunctions(self, name, funcobj)`
- [K00945] signature `_pytest.python.Module._getobj(self)`
- [K00946] signature `_pytest.python.Module.collect(self)`
- [K00947] signature `_pytest.python.Module._inject_setup_module_fixture(self)`
- [K00948] signature `_pytest.python.Module._inject_setup_function_fixture(self)`
- [K00949] signature `_pytest.python.Module._importtestmodule(self)`
- [K00950] signature `_pytest.python.Package.__init__(self, fspath, parent=None, config=None, session=None, nodeid=None)`
- [K00951] signature `_pytest.python.Package.setup(self)`
- [K00952] signature `_pytest.python.Package._recurse(self, dirpath)`
- [K00953] signature `_pytest.python.Package.gethookproxy(self, fspath)`
- [K00954] signature `_pytest.python.Package._collectfile(self, path, handle_dupes=True)`
- [K00955] signature `_pytest.python.Package.isinitpath(self, path)`
- [K00956] signature `_pytest.python.Package.collect(self)`
- [K00957] signature `_pytest.python._get_xunit_setup_teardown(holder, attr_name, param_obj=None)`
- [K00958] signature `_pytest.python._call_with_optional_argument(func, arg)`
- [K00959] signature `_pytest.python._get_non_fixture_func(obj, name)`

## 2. docs/memory/src/_pytest/config/argparsing.part02.md

router: score=82.797, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/config/argparsing.py)
source: `src/_pytest/config/argparsing.py`

- [K00380] signature `_pytest.config.argparsing.OptionGroup.__init__(self, name, description='', parser=None)`
- [K00381] signature `_pytest.config.argparsing.OptionGroup.addoption(self, *optnames, **attrs)`
- [K00382] signature `_pytest.config.argparsing.OptionGroup._addoption(self, *optnames, **attrs)`
- [K00383] signature `_pytest.config.argparsing.OptionGroup._addoption_instance(self, option, shortupper=False)`
- [K00384] signature `_pytest.config.argparsing.MyOptionParser.__init__(self, parser, extra_info=None, prog=None)`
- [K00385] signature `_pytest.config.argparsing.MyOptionParser.error(self, message)`
- [K00386] signature `_pytest.config.argparsing.MyOptionParser.parse_args(self, args=None, namespace=None)`
- [K00387] signature `_pytest.config.argparsing.DropShorterLongHelpFormatter._format_action_invocation(self, action)`

## 3. docs/memory/src/_pytest/python_api.part01.md

router: score=82.104, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/python_api.py)
source: `src/_pytest/python_api.py`

- [K01001] signature `_pytest.python_api._cmp_raises_type_error(self, other)`
- [K01002] signature `_pytest.python_api._non_numeric_type_error(value, at)`
- [K01003] signature `_pytest.python_api.ApproxBase.__init__(self, expected, rel=None, abs=None, nan_ok=False)`
- [K01004] signature `_pytest.python_api.ApproxBase._approx_scalar(self, x)`
- [K01005] signature `_pytest.python_api.ApproxBase._yield_comparisons(self, actual)`
- [K01006] signature `_pytest.python_api.ApproxBase._check_type(self)`
- [K01007] signature `_pytest.python_api._recursive_list_map(f, x)`
- [K01008] signature `_pytest.python_api.ApproxNumpy._yield_comparisons(self, actual)`
- [K01009] signature `_pytest.python_api.ApproxMapping._yield_comparisons(self, actual)`
- [K01010] signature `_pytest.python_api.ApproxMapping._check_type(self)`
- [K01011] signature `_pytest.python_api.ApproxSequencelike._yield_comparisons(self, actual)`
- [K01012] signature `_pytest.python_api.ApproxSequencelike._check_type(self)`
- [K01013] signature `_pytest.python_api.ApproxScalar.tolerance(self)`
- [K01014] signature `_pytest.python_api.approx(expected, rel=None, abs=None, nan_ok=False)`
- [K01015] signature `_pytest.python_api._is_numpy_array(obj)`
- [K01016] signature `_pytest.python_api.raises(expected_exception, *args, **kwargs)`
- [K01017] signature `_pytest.python_api.RaisesContext.__init__(self, expected_exception, message, match_expr)`

## 4. docs/memory/src/_pytest/pytester.part05.md

router: score=79.969, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/pytester.py)
source: `src/_pytest/pytester.py`

- [K00898] signature `_pytest.pytester.Testdir.run(self, *cmdargs, **kwargs)`
- [K00899] signature `_pytest.pytester.Testdir._dump_lines(self, lines, fp)`
- [K00900] signature `_pytest.pytester.Testdir._getpytestargs(self)`
- [K00901] signature `_pytest.pytester.Testdir.runpython(self, script)`
- [K00902] signature `_pytest.pytester.Testdir.runpython_c(self, command)`
- [K00903] signature `_pytest.pytester.Testdir.runpytest_subprocess(self, *args, **kwargs)`
- [K00904] signature `_pytest.pytester.Testdir.spawn_pytest(self, string, expect_timeout=10.0)`
- [K00905] signature `_pytest.pytester.Testdir.spawn(self, cmd, expect_timeout=10.0)`
- [K00906] signature `_pytest.pytester.getdecoded(out)`
- [K00907] signature `_pytest.pytester.LineComp.__init__(self)`
- [K00908] signature `_pytest.pytester.LineComp.assert_contains_lines(self, lines2)`
- [K00909] signature `_pytest.pytester.LineMatcher.__init__(self, lines)`
- [K00910] signature `_pytest.pytester.LineMatcher.str(self)`
- [K00911] signature `_pytest.pytester.LineMatcher._getlines(self, lines2)`
- [K00912] signature `_pytest.pytester.LineMatcher.fnmatch_lines_random(self, lines2)`
- [K00913] signature `_pytest.pytester.LineMatcher.re_match_lines_random(self, lines2)`
- [K00914] signature `_pytest.pytester.LineMatcher._match_lines_random(self, lines2, match_func)`
- [K00915] signature `_pytest.pytester.LineMatcher.get_lines_after(self, fnline)`
- [K00916] signature `_pytest.pytester.LineMatcher._log(self, *args)`
