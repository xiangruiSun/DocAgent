# Repository memory packet

Recorded at revision f506682abeaa. The repository may have changed since.

## 1. docs/memory/src/_pytest/mark/evaluate.part01.md

router: score=181.744, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/mark/evaluate.py)
source: `src/_pytest/mark/evaluate.py`

- [K00739] signature `_pytest.mark.evaluate.cached_eval(config: Config, expr: str, d: Dict[str, object])`
- [K00740] signature `_pytest.mark.evaluate.MarkEvaluator.__init__(self, item, name)`
- [K00741] signature `_pytest.mark.evaluate.MarkEvaluator.wasvalid(self)`
- [K00742] signature `_pytest.mark.evaluate.MarkEvaluator._get_marks(self)`
- [K00743] signature `_pytest.mark.evaluate.MarkEvaluator.invalidraise(self, exc)`
- [K00744] signature `_pytest.mark.evaluate.MarkEvaluator.istrue(self)`
- [K00745] signature `_pytest.mark.evaluate.MarkEvaluator._getglobals(self)`
- [K00746] signature `_pytest.mark.evaluate.MarkEvaluator._istrue(self)`
- [K00747] signature `_pytest.mark.evaluate.MarkEvaluator.get(self, attr, default=None)`
- [K00748] signature `_pytest.mark.evaluate.MarkEvaluator.getexplanation(self)`

## 2. docs/memory/src/_pytest/mark/expression.part01.md

router: score=130.211, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/mark/expression.py)
source: `src/_pytest/mark/expression.py`

- [K00749] signature `_pytest.mark.expression.ParseError.__init__(self, column: int, message: str)`
- [K00750] signature `_pytest.mark.expression.Scanner.__init__(self, input: str)`
- [K00751] signature `_pytest.mark.expression.Scanner.lex(self, input: str)`
- [K00752] signature `_pytest.mark.expression.Scanner.accept(self, type: TokenType, *, reject: bool=False)`
- [K00753] signature `_pytest.mark.expression.Scanner.reject(self, expected: Sequence[TokenType])`
- [K00754] signature `_pytest.mark.expression.expression(s: Scanner)`
- [K00755] signature `_pytest.mark.expression.expr(s: Scanner)`
- [K00756] signature `_pytest.mark.expression.and_expr(s: Scanner)`
- [K00757] signature `_pytest.mark.expression.not_expr(s: Scanner)`
- [K00758] signature `_pytest.mark.expression.MatcherAdapter.__init__(self, matcher: Callable[[str], bool])`
- [K00759] signature `_pytest.mark.expression.Expression.__init__(self, code: types.CodeType)`
- [K00760] signature `_pytest.mark.expression.Expression.compile(self, input: str)`
- [K00761] signature `_pytest.mark.expression.Expression.evaluate(self, matcher: Callable[[str], bool])`

## 3. docs/memory/src/_pytest/mark/__init__.part01.md

router: score=121.062, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/mark/__init__.py)
source: `src/_pytest/mark/__init__.py`

- [K00729] signature `_pytest.mark.param(*values, **kw)`
- [K00730] signature `_pytest.mark.pytest_addoption(parser)`
- [K00731] signature `_pytest.mark.pytest_cmdline_main(config)`
- [K00732] signature `_pytest.mark.KeywordMatcher.from_item(cls, item: 'Item')`
- [K00733] signature `_pytest.mark.deselect_by_keyword(items, config)`
- [K00734] signature `_pytest.mark.MarkMatcher.from_item(cls, item)`
- [K00735] signature `_pytest.mark.deselect_by_mark(items, config)`
- [K00736] signature `_pytest.mark.pytest_collection_modifyitems(items, config)`
- [K00737] signature `_pytest.mark.pytest_configure(config)`
- [K00738] signature `_pytest.mark.pytest_unconfigure(config)`

## 4. docs/memory/src/_pytest/mark/structures.part01.md

router: score=121.062, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/mark/structures.py)
source: `src/_pytest/mark/structures.py`

- [K00762] default `_pytest.mark.structures.EMPTY_PARAMETERSET_OPTION = 'empty_parameter_set_mark'`
- [K00763] signature `_pytest.mark.structures.istestfunc(func)`
- [K00764] signature `_pytest.mark.structures.get_empty_parameterset_mark(config, argnames, func)`
- [K00765] signature `_pytest.mark.structures.ParameterSet.param(cls, *values, marks=(), id=None)`
- [K00766] signature `_pytest.mark.structures.ParameterSet.extract_from(cls, parameterset, force_tuple=False)`
- [K00767] signature `_pytest.mark.structures.ParameterSet._parse_parametrize_args(argnames, argvalues, *args, **kwargs)`
- [K00768] signature `_pytest.mark.structures.ParameterSet._parse_parametrize_parameters(argvalues, force_tuple)`
- [K00769] signature `_pytest.mark.structures.ParameterSet._for_parametrize(cls, argnames, argvalues, func, config, function_definition)`
- [K00770] signature `_pytest.mark.structures.Mark._has_param_ids(self)`
- [K00771] signature `_pytest.mark.structures.Mark.combined_with(self, other: 'Mark')`
- [K00772] signature `_pytest.mark.structures.MarkDecorator.name(self)`
- [K00773] signature `_pytest.mark.structures.MarkDecorator.args(self)`
- [K00774] signature `_pytest.mark.structures.MarkDecorator.kwargs(self)`
- [K00775] signature `_pytest.mark.structures.MarkDecorator.markname(self)`
- [K00776] signature `_pytest.mark.structures.MarkDecorator.with_args(self, *args: object, **kwargs: object)`
- [K00777] signature `_pytest.mark.structures.get_unpacked_marks(obj)`

## 5. docs/memory/src/_pytest/mark/structures.part02.md

router: score=118.685, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/mark/structures.py)
source: `src/_pytest/mark/structures.py`

- [K00778] signature `_pytest.mark.structures.normalize_mark_list(mark_list: Iterable[Union[Mark, MarkDecorator]])`
- [K00779] signature `_pytest.mark.structures.store_mark(obj, mark: Mark)`
- [K00780] signature `_pytest.mark.structures.NodeKeywords.__init__(self, node)`
- [K00781] signature `_pytest.mark.structures.NodeKeywords._seen(self)`
