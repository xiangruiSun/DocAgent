# Repository memory packet

Recorded at revision e393a7389071. The repository may have changed since.

## 1. docs/memory/src/_pytest/assertion/util.part01.md

router: score=98.963, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/assertion/util.py)
source: `src/_pytest/assertion/util.py`

- [K00163] signature `_pytest.assertion.util.ecu(s)`
- [K00164] signature `_pytest.assertion.util.format_explanation(explanation)`
- [K00165] signature `_pytest.assertion.util._split_explanation(explanation)`
- [K00166] signature `_pytest.assertion.util._format_lines(lines)`
- [K00167] signature `_pytest.assertion.util.issequence(x)`
- [K00168] signature `_pytest.assertion.util.istext(x)`
- [K00169] signature `_pytest.assertion.util.isdict(x)`
- [K00170] signature `_pytest.assertion.util.isset(x)`
- [K00171] signature `_pytest.assertion.util.isdatacls(obj)`
- [K00172] signature `_pytest.assertion.util.isattrs(obj)`
- [K00173] signature `_pytest.assertion.util.isiterable(obj)`
- [K00174] signature `_pytest.assertion.util.assertrepr_compare(config, op, left, right)`
- [K00175] signature `_pytest.assertion.util._diff_text(left, right, verbose=0)`
- [K00176] signature `_pytest.assertion.util._compare_eq_verbose(left, right)`
- [K00177] signature `_pytest.assertion.util._compare_eq_iterable(left, right, verbose=0)`
- [K00178] signature `_pytest.assertion.util._compare_eq_sequence(left, right, verbose=0)`
- [K00179] signature `_pytest.assertion.util._compare_eq_set(left, right, verbose=0)`
- [K00180] signature `_pytest.assertion.util._compare_eq_dict(left, right, verbose=0)`
- [K00181] signature `_pytest.assertion.util._compare_eq_cls(left, right, verbose, type_fns)`
- [K00182] signature `_pytest.assertion.util._notin_text(term, text, verbose=0)`

## 2. docs/memory/src/_pytest/assertion/__init__.part01.md

router: score=97.091, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/assertion/__init__.py)
source: `src/_pytest/assertion/__init__.py`

- [K00100] signature `_pytest.assertion.pytest_addoption(parser)`
- [K00101] signature `_pytest.assertion.register_assert_rewrite(*names)`
- [K00102] signature `_pytest.assertion.DummyRewriteHook.mark_rewrite(self, *names)`
- [K00103] signature `_pytest.assertion.AssertionState.__init__(self, config, mode)`
- [K00104] signature `_pytest.assertion.install_importhook(config)`
- [K00105] signature `_pytest.assertion.pytest_collection(session)`
- [K00106] signature `_pytest.assertion.pytest_runtest_setup(item)`
- [K00107] signature `_pytest.assertion.pytest_runtest_teardown(item)`
- [K00108] signature `_pytest.assertion.pytest_sessionfinish(session)`

## 3. docs/memory/src/_pytest/assertion/truncate.part01.md

router: score=97.091, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/assertion/truncate.py)
source: `src/_pytest/assertion/truncate.py`

- [K00156] default `_pytest.assertion.truncate.DEFAULT_MAX_LINES = 8`
- [K00157] default `_pytest.assertion.truncate.USAGE_MSG = "use '-vv' to show"`
- [K00158] signature `_pytest.assertion.truncate.truncate_if_required(explanation, item, max_length=None)`
- [K00159] signature `_pytest.assertion.truncate._should_truncate_item(item)`
- [K00160] signature `_pytest.assertion.truncate._running_on_ci()`
- [K00161] signature `_pytest.assertion.truncate._truncate_explanation(input_lines, max_lines=None, max_chars=None)`
- [K00162] signature `_pytest.assertion.truncate._truncate_by_char_count(input_lines, max_chars)`

## 4. docs/memory/src/_pytest/assertion/rewrite.part01.md

router: score=94.775, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/assertion/rewrite.py)
source: `src/_pytest/assertion/rewrite.py`

- [K00109] signature `_pytest.assertion.rewrite.AssertionRewritingHook.__init__(self, config)`
- [K00110] signature `_pytest.assertion.rewrite.AssertionRewritingHook.set_session(self, session)`
- [K00111] signature `_pytest.assertion.rewrite.AssertionRewritingHook._imp_find_module(self, name, path=None)`
- [K00112] signature `_pytest.assertion.rewrite.AssertionRewritingHook.find_module(self, name, path=None)`
- [K00113] signature `_pytest.assertion.rewrite.AssertionRewritingHook._early_rewrite_bailout(self, name, state)`
- [K00114] signature `_pytest.assertion.rewrite.AssertionRewritingHook._should_rewrite(self, name, fn_pypath, state)`
- [K00115] signature `_pytest.assertion.rewrite.AssertionRewritingHook._is_marked_for_rewrite(self, name, state)`
- [K00116] signature `_pytest.assertion.rewrite.AssertionRewritingHook.mark_rewrite(self, *names)`
- [K00117] signature `_pytest.assertion.rewrite.AssertionRewritingHook._warn_already_imported(self, name)`
- [K00118] signature `_pytest.assertion.rewrite.AssertionRewritingHook.load_module(self, name)`
- [K00119] signature `_pytest.assertion.rewrite.AssertionRewritingHook.is_package(self, name)`
- [K00120] signature `_pytest.assertion.rewrite.AssertionRewritingHook._register_with_pkg_resources(cls)`
- [K00121] signature `_pytest.assertion.rewrite.AssertionRewritingHook.get_data(self, pathname)`
- [K00122] signature `_pytest.assertion.rewrite._write_pyc(state, co, source_stat, pyc)`

## 5. docs/memory/src/_pytest/assertion/rewrite.part02.md

router: score=94.775, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/assertion/rewrite.py)
source: `src/_pytest/assertion/rewrite.py`

- [K00123] default `_pytest.assertion.rewrite.BOM_UTF8 = 'ï»¿'`
- [K00124] signature `_pytest.assertion.rewrite._rewrite_test(config, fn)`
- [K00125] signature `_pytest.assertion.rewrite._read_pyc(source, pyc, trace=lambda x: None)`
- [K00126] signature `_pytest.assertion.rewrite.rewrite_asserts(mod, module_path=None, config=None)`
- [K00127] signature `_pytest.assertion.rewrite._saferepr(obj)`
- [K00128] signature `_pytest.assertion.rewrite._format_assertmsg(obj)`
- [K00129] signature `_pytest.assertion.rewrite._should_repr_global_name(obj)`
- [K00130] signature `_pytest.assertion.rewrite._format_boolop(explanations, is_or)`
- [K00131] signature `_pytest.assertion.rewrite._call_reprcompare(ops, results, expls, each_obj)`
- [K00132] signature `_pytest.assertion.rewrite.set_location(node, lineno, col_offset)`
- [K00133] signature `_pytest.assertion.rewrite.AssertionRewriter.__init__(self, module_path, config)`
- [K00134] signature `_pytest.assertion.rewrite.AssertionRewriter.run(self, mod)`
- [K00135] signature `_pytest.assertion.rewrite.AssertionRewriter.is_rewrite_disabled(docstring)`
- [K00136] signature `_pytest.assertion.rewrite.AssertionRewriter.variable(self)`
- [K00137] signature `_pytest.assertion.rewrite.AssertionRewriter.assign(self, expr)`
- [K00138] signature `_pytest.assertion.rewrite.AssertionRewriter.display(self, expr)`
- [K00139] signature `_pytest.assertion.rewrite.AssertionRewriter.helper(self, name, *args)`
