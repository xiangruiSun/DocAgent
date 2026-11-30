# Repository memory packet

Recorded at revision e3e57a755b03. The repository may have changed since.

## 1. docs/memory/src/_pytest/reports.part02.md

router: score=115.648, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/reports.py)
source: `src/_pytest/reports.py`

- [K01042] signature `_pytest.reports.CollectReport.location(self)`
- [K01043] signature `_pytest.reports.CollectErrorRepr.__init__(self, msg)`
- [K01044] signature `_pytest.reports.CollectErrorRepr.toterminal(self, out)`
- [K01045] signature `_pytest.reports.pytest_report_to_serializable(report)`
- [K01046] signature `_pytest.reports.pytest_report_from_serializable(data)`

## 2. docs/memory/src/_pytest/reports.part01.md

router: score=112.907, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/reports.py)
source: `src/_pytest/reports.py`

- [K01024] signature `_pytest.reports.getslaveinfoline(node)`
- [K01025] signature `_pytest.reports.BaseReport.__init__(self, **kw)`
- [K01026] signature `_pytest.reports.BaseReport.toterminal(self, out)`
- [K01027] signature `_pytest.reports.BaseReport.get_sections(self, prefix)`
- [K01028] signature `_pytest.reports.BaseReport.longreprtext(self)`
- [K01029] signature `_pytest.reports.BaseReport.caplog(self)`
- [K01030] signature `_pytest.reports.BaseReport.capstdout(self)`
- [K01031] signature `_pytest.reports.BaseReport.capstderr(self)`
- [K01032] signature `_pytest.reports.BaseReport.fspath(self)`
- [K01033] signature `_pytest.reports.BaseReport.count_towards_summary(self)`
- [K01034] signature `_pytest.reports.BaseReport.head_line(self)`
- [K01035] signature `_pytest.reports.BaseReport._get_verbose_word(self, config)`
- [K01036] signature `_pytest.reports.BaseReport._to_json(self)`
- [K01037] signature `_pytest.reports.BaseReport._from_json(cls, reportdict)`
- [K01038] signature `_pytest.reports._report_unserialization_failure(type_name, report_class, reportdict)`
- [K01039] signature `_pytest.reports.TestReport.__init__(self, nodeid, location, keywords, outcome, longrepr, when, sections=(), duration=0, user_properties=None, **extra)`
- [K01040] signature `_pytest.reports.TestReport.from_item_and_call(cls, item, call)`
- [K01041] signature `_pytest.reports.CollectReport.__init__(self, nodeid, outcome, longrepr, result, sections=(), **extra)`

## 3. docs/memory/src/_pytest/assertion/rewrite.part02.md

router: score=106.802, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/assertion/rewrite.py)
source: `src/_pytest/assertion/rewrite.py`

- [K00122] default `_pytest.assertion.rewrite.BOM_UTF8 = 'ï»¿'`
- [K00123] signature `_pytest.assertion.rewrite._rewrite_test(config, fn)`
- [K00124] signature `_pytest.assertion.rewrite._read_pyc(source, pyc, trace=lambda x: None)`
- [K00125] signature `_pytest.assertion.rewrite.rewrite_asserts(mod, module_path=None, config=None)`
- [K00126] signature `_pytest.assertion.rewrite._saferepr(obj)`
- [K00127] signature `_pytest.assertion.rewrite._format_assertmsg(obj)`
- [K00128] signature `_pytest.assertion.rewrite._should_repr_global_name(obj)`
- [K00129] signature `_pytest.assertion.rewrite._format_boolop(explanations, is_or)`
- [K00130] signature `_pytest.assertion.rewrite._call_reprcompare(ops, results, expls, each_obj)`
- [K00131] signature `_pytest.assertion.rewrite.set_location(node, lineno, col_offset)`
- [K00132] signature `_pytest.assertion.rewrite.AssertionRewriter.__init__(self, module_path, config)`
- [K00133] signature `_pytest.assertion.rewrite.AssertionRewriter.run(self, mod)`
- [K00134] signature `_pytest.assertion.rewrite.AssertionRewriter.is_rewrite_disabled(docstring)`
- [K00135] signature `_pytest.assertion.rewrite.AssertionRewriter.variable(self)`
- [K00136] signature `_pytest.assertion.rewrite.AssertionRewriter.assign(self, expr)`
- [K00137] signature `_pytest.assertion.rewrite.AssertionRewriter.display(self, expr)`
- [K00138] signature `_pytest.assertion.rewrite.AssertionRewriter.helper(self, name, *args)`

## 4. docs/memory/src/_pytest/assertion/rewrite.part03.md

router: score=106.802, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/assertion/rewrite.py)
source: `src/_pytest/assertion/rewrite.py`

- [K00139] signature `_pytest.assertion.rewrite.AssertionRewriter.builtin(self, name)`
- [K00140] signature `_pytest.assertion.rewrite.AssertionRewriter.explanation_param(self, expr)`
- [K00141] signature `_pytest.assertion.rewrite.AssertionRewriter.push_format_context(self)`
- [K00142] signature `_pytest.assertion.rewrite.AssertionRewriter.pop_format_context(self, expl_expr)`
- [K00143] signature `_pytest.assertion.rewrite.AssertionRewriter.generic_visit(self, node)`
- [K00144] signature `_pytest.assertion.rewrite.AssertionRewriter.visit_Assert(self, assert_)`
- [K00145] signature `_pytest.assertion.rewrite.AssertionRewriter.warn_about_none_ast(self, node, module_path, lineno)`
- [K00146] signature `_pytest.assertion.rewrite.AssertionRewriter.visit_Name(self, name)`
- [K00147] signature `_pytest.assertion.rewrite.AssertionRewriter.visit_BoolOp(self, boolop)`
- [K00148] signature `_pytest.assertion.rewrite.AssertionRewriter.visit_UnaryOp(self, unary)`
- [K00149] signature `_pytest.assertion.rewrite.AssertionRewriter.visit_BinOp(self, binop)`
- [K00150] signature `_pytest.assertion.rewrite.AssertionRewriter.visit_Call_35(self, call)`
- [K00151] signature `_pytest.assertion.rewrite.AssertionRewriter.visit_Starred(self, starred)`
- [K00152] signature `_pytest.assertion.rewrite.AssertionRewriter.visit_Call_legacy(self, call)`
- [K00153] signature `_pytest.assertion.rewrite.AssertionRewriter.visit_Attribute(self, attr)`

## 5. docs/memory/src/_pytest/assertion/__init__.part01.md

router: score=101.921, authority=current-state, freshness=no finding
source: `src/_pytest/assertion/__init__.py`

- [K00099] signature `_pytest.assertion.pytest_addoption(parser)`
- [K00100] signature `_pytest.assertion.register_assert_rewrite(*names)`
- [K00101] signature `_pytest.assertion.DummyRewriteHook.mark_rewrite(self, *names)`
- [K00102] signature `_pytest.assertion.AssertionState.__init__(self, config, mode)`
- [K00103] signature `_pytest.assertion.install_importhook(config)`
- [K00104] signature `_pytest.assertion.pytest_collection(session)`
- [K00105] signature `_pytest.assertion.pytest_runtest_setup(item)`
- [K00106] signature `_pytest.assertion.pytest_runtest_teardown(item)`
- [K00107] signature `_pytest.assertion.pytest_sessionfinish(session)`
