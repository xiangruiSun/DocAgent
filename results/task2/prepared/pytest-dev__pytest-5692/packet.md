# Repository memory packet

Recorded at revision 4f9bf028f503. The repository may have changed since.

## 1. docs/memory/src/_pytest/reports.part02.md

router: score=118.522, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/reports.py)
source: `src/_pytest/reports.py`

- [K01050] signature `_pytest.reports.CollectReport.location(self)`
- [K01051] signature `_pytest.reports.CollectErrorRepr.__init__(self, msg)`
- [K01052] signature `_pytest.reports.CollectErrorRepr.toterminal(self, out)`
- [K01053] signature `_pytest.reports.pytest_report_to_serializable(report)`
- [K01054] signature `_pytest.reports.pytest_report_from_serializable(data)`

## 2. docs/memory/src/_pytest/reports.part01.md

router: score=115.77, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/reports.py)
source: `src/_pytest/reports.py`

- [K01032] signature `_pytest.reports.getslaveinfoline(node)`
- [K01033] signature `_pytest.reports.BaseReport.__init__(self, **kw)`
- [K01034] signature `_pytest.reports.BaseReport.toterminal(self, out)`
- [K01035] signature `_pytest.reports.BaseReport.get_sections(self, prefix)`
- [K01036] signature `_pytest.reports.BaseReport.longreprtext(self)`
- [K01037] signature `_pytest.reports.BaseReport.caplog(self)`
- [K01038] signature `_pytest.reports.BaseReport.capstdout(self)`
- [K01039] signature `_pytest.reports.BaseReport.capstderr(self)`
- [K01040] signature `_pytest.reports.BaseReport.fspath(self)`
- [K01041] signature `_pytest.reports.BaseReport.count_towards_summary(self)`
- [K01042] signature `_pytest.reports.BaseReport.head_line(self)`
- [K01043] signature `_pytest.reports.BaseReport._get_verbose_word(self, config)`
- [K01044] signature `_pytest.reports.BaseReport._to_json(self)`
- [K01045] signature `_pytest.reports.BaseReport._from_json(cls, reportdict)`
- [K01046] signature `_pytest.reports._report_unserialization_failure(type_name, report_class, reportdict)`
- [K01047] signature `_pytest.reports.TestReport.__init__(self, nodeid, location, keywords, outcome, longrepr, when, sections=(), duration=0, user_properties=None, **extra)`
- [K01048] signature `_pytest.reports.TestReport.from_item_and_call(cls, item, call)`
- [K01049] signature `_pytest.reports.CollectReport.__init__(self, nodeid, outcome, longrepr, result, sections=(), **extra)`

## 3. docs/memory/src/_pytest/pytester.part03.md

router: score=78.439, authority=current-state, freshness=no finding
source: `src/_pytest/pytester.py`

- [K00869] signature `_pytest.pytester.SysModulesSnapshot.__init__(self, preserve=None)`
- [K00870] signature `_pytest.pytester.SysModulesSnapshot.restore(self)`
- [K00871] signature `_pytest.pytester.SysPathsSnapshot.__init__(self)`
- [K00872] signature `_pytest.pytester.SysPathsSnapshot.restore(self)`
- [K00873] signature `_pytest.pytester.Testdir.__init__(self, request, tmpdir_factory)`
- [K00874] signature `_pytest.pytester.Testdir.finalize(self)`
- [K00875] signature `_pytest.pytester.Testdir.make_hook_recorder(self, pluginmanager)`
- [K00876] signature `_pytest.pytester.Testdir.chdir(self)`
- [K00877] signature `_pytest.pytester.Testdir._makefile(self, ext, args, kwargs, encoding='utf-8')`
- [K00878] signature `_pytest.pytester.Testdir.makefile(self, ext, *args, **kwargs)`
- [K00879] signature `_pytest.pytester.Testdir.makeconftest(self, source)`
- [K00880] signature `_pytest.pytester.Testdir.makeini(self, source)`
- [K00881] signature `_pytest.pytester.Testdir.getinicfg(self, source)`
- [K00882] signature `_pytest.pytester.Testdir.makepyfile(self, *args, **kwargs)`
- [K00883] signature `_pytest.pytester.Testdir.maketxtfile(self, *args, **kwargs)`
- [K00884] signature `_pytest.pytester.Testdir.syspathinsert(self, path=None)`
- [K00885] signature `_pytest.pytester.Testdir.mkdir(self, name)`
- [K00886] signature `_pytest.pytester.Testdir.mkpydir(self, name)`
- [K00887] signature `_pytest.pytester.Testdir.copy_example(self, name=None)`

## 4. docs/memory/src/_pytest/deprecated.part01.md

router: score=78.151, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/deprecated.py)
source: `src/_pytest/deprecated.py`

- [K00406] default `_pytest.deprecated.YIELD_TESTS = 'yield tests were removed in pytest 4.0 - {name} will be ignored'`
- [K00407] default `_pytest.deprecated.CFG_PYTEST_SECTION = '[pytest] section in {filename} files is no longer supported, change to [tool:pytest] instead.'`

## 5. docs/memory/src/_pytest/junitxml.part01.md

router: score=76.704, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/junitxml.py)
source: `src/_pytest/junitxml.py`

- [K00589] signature `_pytest.junitxml.bin_xml_escape(arg)`
- [K00590] signature `_pytest.junitxml.merge_family(left, right)`
- [K00591] signature `_pytest.junitxml._NodeReporter.__init__(self, nodeid, xml)`
- [K00592] signature `_pytest.junitxml._NodeReporter.append(self, node)`
- [K00593] signature `_pytest.junitxml._NodeReporter.add_property(self, name, value)`
- [K00594] signature `_pytest.junitxml._NodeReporter.add_attribute(self, name, value)`
- [K00595] signature `_pytest.junitxml._NodeReporter.make_properties_node(self)`
- [K00596] signature `_pytest.junitxml._NodeReporter.record_testreport(self, testreport)`
- [K00597] signature `_pytest.junitxml._NodeReporter.to_xml(self)`
- [K00598] signature `_pytest.junitxml._NodeReporter._add_simple(self, kind, message, data=None)`
- [K00599] signature `_pytest.junitxml._NodeReporter.write_captured_output(self, report)`
- [K00600] signature `_pytest.junitxml._NodeReporter.append_pass(self, report)`
- [K00601] signature `_pytest.junitxml._NodeReporter.append_failure(self, report)`
- [K00602] signature `_pytest.junitxml._NodeReporter.append_collect_error(self, report)`
- [K00603] signature `_pytest.junitxml._NodeReporter.append_collect_skipped(self, report)`
- [K00604] signature `_pytest.junitxml._NodeReporter.append_error(self, report)`
- [K00605] signature `_pytest.junitxml._NodeReporter.append_skipped(self, report)`
- [K00606] signature `_pytest.junitxml._NodeReporter.finalize(self)`
