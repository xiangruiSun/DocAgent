# Repository memory packet

Recorded at revision 1824349f7429. The repository may have changed since.

## 1. docs/memory/src/pytest/collect.part01.md

router: score=113.936, authority=current-state, freshness=stale-document (covered file changed: src/pytest/collect.py)
source: `src/pytest/collect.py`

- [K01399] signature `pytest.collect.FakeCollectModule.__init__(self)`

## 2. docs/memory/src/_pytest/assertion/truncate.part01.md

router: score=110.03, authority=current-state, freshness=no finding
source: `src/_pytest/assertion/truncate.py`

- [K00168] default `_pytest.assertion.truncate.DEFAULT_MAX_LINES = 8`
- [K00169] default `_pytest.assertion.truncate.USAGE_MSG = "use '-vv' to show"`
- [K00170] signature `_pytest.assertion.truncate.truncate_if_required(explanation: List[str], item: Item, max_length: Optional[int]=None)`
- [K00171] signature `_pytest.assertion.truncate._should_truncate_item(item: Item)`
- [K00172] signature `_pytest.assertion.truncate._truncate_explanation(input_lines: List[str], max_lines: Optional[int]=None, max_chars: Optional[int]=None)`
- [K00173] signature `_pytest.assertion.truncate._truncate_by_char_count(input_lines: List[str], max_chars: int)`

## 3. docs/memory/src/_pytest/assertion/rewrite.part03.md

router: score=109.948, authority=current-state, freshness=no finding
source: `src/_pytest/assertion/rewrite.py`

- [K00145] signature `_pytest.assertion.rewrite.AssertionRewriter.__init__(self, module_path: Optional[str], config: Optional[Config], source: bytes)`
- [K00146] signature `_pytest.assertion.rewrite.AssertionRewriter.run(self, mod: ast.Module)`
- [K00147] signature `_pytest.assertion.rewrite.AssertionRewriter.is_rewrite_disabled(docstring: str)`
- [K00148] signature `_pytest.assertion.rewrite.AssertionRewriter.variable(self)`
- [K00149] signature `_pytest.assertion.rewrite.AssertionRewriter.assign(self, expr: ast.expr)`
- [K00150] signature `_pytest.assertion.rewrite.AssertionRewriter.display(self, expr: ast.expr)`
- [K00151] signature `_pytest.assertion.rewrite.AssertionRewriter.helper(self, name: str, *args: ast.expr)`
- [K00152] signature `_pytest.assertion.rewrite.AssertionRewriter.builtin(self, name: str)`
- [K00153] signature `_pytest.assertion.rewrite.AssertionRewriter.explanation_param(self, expr: ast.expr)`
- [K00154] signature `_pytest.assertion.rewrite.AssertionRewriter.push_format_context(self)`
- [K00155] signature `_pytest.assertion.rewrite.AssertionRewriter.pop_format_context(self, expl_expr: ast.expr)`
- [K00156] signature `_pytest.assertion.rewrite.AssertionRewriter.generic_visit(self, node: ast.AST)`
- [K00157] signature `_pytest.assertion.rewrite.AssertionRewriter.visit_Assert(self, assert_: ast.Assert)`
- [K00158] signature `_pytest.assertion.rewrite.AssertionRewriter.visit_Name(self, name: ast.Name)`

## 4. docs/memory/src/_pytest/assertion/__init__.part01.md

router: score=109.856, authority=current-state, freshness=no finding
source: `src/_pytest/assertion/__init__.py`

- [K00111] signature `_pytest.assertion.pytest_addoption(parser: Parser)`
- [K00112] signature `_pytest.assertion.register_assert_rewrite(*names: str)`
- [K00113] signature `_pytest.assertion.DummyRewriteHook.mark_rewrite(self, *names: str)`
- [K00114] signature `_pytest.assertion.AssertionState.__init__(self, config: Config, mode)`
- [K00115] signature `_pytest.assertion.install_importhook(config: Config)`
- [K00116] signature `_pytest.assertion.pytest_collection(session: 'Session')`
- [K00117] signature `_pytest.assertion.pytest_runtest_protocol(item: Item)`
- [K00118] signature `_pytest.assertion.pytest_sessionfinish(session: 'Session')`
- [K00119] signature `_pytest.assertion.pytest_assertrepr_compare(config: Config, op: str, left: Any, right: Any)`

## 5. docs/memory/src/_pytest/assertion/rewrite.part02.md

router: score=108.562, authority=current-state, freshness=no finding
source: `src/_pytest/assertion/rewrite.py`

- [K00131] signature `_pytest.assertion.rewrite._write_pyc_fp(fp: IO[bytes], source_stat: os.stat_result, co: types.CodeType)`
- [K00132] signature `_pytest.assertion.rewrite._rewrite_test(fn: Path, config: Config)`
- [K00133] signature `_pytest.assertion.rewrite._read_pyc(source: Path, pyc: Path, trace: Callable[[str], None]=lambda x: None)`
- [K00134] signature `_pytest.assertion.rewrite.rewrite_asserts(mod: ast.Module, source: bytes, module_path: Optional[str]=None, config: Optional[Config]=None)`
- [K00135] signature `_pytest.assertion.rewrite._saferepr(obj: object)`
- [K00136] signature `_pytest.assertion.rewrite._get_maxsize_for_saferepr(config: Optional[Config])`
- [K00137] signature `_pytest.assertion.rewrite._format_assertmsg(obj: object)`
- [K00138] signature `_pytest.assertion.rewrite._should_repr_global_name(obj: object)`
- [K00139] signature `_pytest.assertion.rewrite._format_boolop(explanations: Iterable[str], is_or: bool)`
- [K00140] signature `_pytest.assertion.rewrite._call_reprcompare(ops: Sequence[str], results: Sequence[bool], expls: Sequence[str], each_obj: Sequence[object])`
- [K00141] signature `_pytest.assertion.rewrite._call_assertion_pass(lineno: int, orig: str, expl: str)`
- [K00142] signature `_pytest.assertion.rewrite._check_if_assertion_pass_impl()`
- [K00143] signature `_pytest.assertion.rewrite.traverse_node(node: ast.AST)`
- [K00144] signature `_pytest.assertion.rewrite._get_assertion_exprs(src: bytes)`
