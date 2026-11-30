# Repository memory packet

Recorded at revision f506682abeaa. The repository may have changed since.

## 1. docs/memory/src/_pytest/mark/evaluate.part01.md

router: score=181.744, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/mark/evaluate.py)
source: `src/_pytest/mark/evaluate.py`

- [K00739] signature `_pytest.mark.evaluate.cached_eval(config: Config, expr: str, d: Dict[str, object])`  [checked: supported]
- [K00740] signature `_pytest.mark.evaluate.MarkEvaluator.__init__(self, item: Item, name: str)`  [repaired from the current source]
- [K00741] signature `_pytest.mark.evaluate.MarkEvaluator.wasvalid(self)`  [checked: supported]
- [K00742] signature `_pytest.mark.evaluate.MarkEvaluator._get_marks(self)`  [unchecked]
- [K00743] signature `_pytest.mark.evaluate.MarkEvaluator.invalidraise(self, exc)`  [unchecked]
- [K00744] signature `_pytest.mark.evaluate.MarkEvaluator.istrue(self)`  [unchecked]
- [K00745] signature `_pytest.mark.evaluate.MarkEvaluator._getglobals(self)`  [unchecked]
- [K00746] signature `_pytest.mark.evaluate.MarkEvaluator._istrue(self)`  [unchecked]
- [K00747] signature `_pytest.mark.evaluate.MarkEvaluator.get(self, attr, default=None)`  [unchecked]
- [K00748] signature `_pytest.mark.evaluate.MarkEvaluator.getexplanation(self)`  [unchecked]

## 2. docs/memory/src/_pytest/mark/expression.part01.md

router: score=130.211, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/mark/expression.py)
source: `src/_pytest/mark/expression.py`

- [K00749] signature `_pytest.mark.expression.ParseError.__init__(self, column: int, message: str)`  [unchecked]
- [K00750] signature `_pytest.mark.expression.Scanner.__init__(self, input: str)`  [unchecked]
- [K00751] signature `_pytest.mark.expression.Scanner.lex(self, input: str)`  [unchecked]
- [K00752] signature `_pytest.mark.expression.Scanner.accept(self, type: TokenType, *, reject: bool=False)`  [unchecked]
- [K00753] signature `_pytest.mark.expression.Scanner.reject(self, expected: Sequence[TokenType])`  [unchecked]
- [K00754] signature `_pytest.mark.expression.expression(s: Scanner)`  [unchecked]
- [K00755] signature `_pytest.mark.expression.expr(s: Scanner)`  [unchecked]
- [K00756] signature `_pytest.mark.expression.and_expr(s: Scanner)`  [unchecked]
- [K00757] signature `_pytest.mark.expression.not_expr(s: Scanner)`  [unchecked]
- [K00758] signature `_pytest.mark.expression.MatcherAdapter.__init__(self, matcher: Callable[[str], bool])`  [unchecked]
- [K00759] signature `_pytest.mark.expression.Expression.__init__(self, code: types.CodeType)`  [unchecked]
- [K00760] signature `_pytest.mark.expression.Expression.compile(self, input: str)`  [unchecked]
- [K00761] signature `_pytest.mark.expression.Expression.evaluate(self, matcher: Callable[[str], bool])`  [unchecked]

## 3. docs/memory/src/_pytest/mark/__init__.part01.md

router: score=121.062, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/mark/__init__.py)
source: `src/_pytest/mark/__init__.py`

- [K00729] signature `_pytest.mark.param(*values, **kw)`  [unchecked]
- [K00730] signature `_pytest.mark.pytest_addoption(parser)`  [unchecked]
- [K00731] signature `_pytest.mark.pytest_cmdline_main(config)`  [unchecked]
- [K00732] signature `_pytest.mark.KeywordMatcher.from_item(cls, item: 'Item')`  [unchecked]
- [K00733] signature `_pytest.mark.deselect_by_keyword(items, config)`  [unchecked]
- [K00734] signature `_pytest.mark.MarkMatcher.from_item(cls, item)`  [unchecked]
- [K00735] signature `_pytest.mark.deselect_by_mark(items, config)`  [unchecked]
- [K00736] signature `_pytest.mark.pytest_collection_modifyitems(items, config)`  [unchecked]
- [K00737] signature `_pytest.mark.pytest_configure(config)`  [unchecked]
- [K00738] signature `_pytest.mark.pytest_unconfigure(config)`  [unchecked]

## 4. docs/memory/src/_pytest/mark/structures.part01.md

router: score=121.062, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/mark/structures.py)
source: `src/_pytest/mark/structures.py`

- [K00762] default `_pytest.mark.structures.EMPTY_PARAMETERSET_OPTION = 'empty_parameter_set_mark'`  [unchecked]
- [K00763] signature `_pytest.mark.structures.istestfunc(func)`  [unchecked]
- [K00764] signature `_pytest.mark.structures.get_empty_parameterset_mark(config, argnames, func)`  [unchecked]
- [K00765] signature `_pytest.mark.structures.ParameterSet.param(cls, *values, marks=(), id=None)`  [unchecked]
- [K00766] signature `_pytest.mark.structures.ParameterSet.extract_from(cls, parameterset, force_tuple=False)`  [unchecked]
- [K00767] signature `_pytest.mark.structures.ParameterSet._parse_parametrize_args(argnames, argvalues, *args, **kwargs)`  [unchecked]
- [K00768] signature `_pytest.mark.structures.ParameterSet._parse_parametrize_parameters(argvalues, force_tuple)`  [unchecked]
- [K00769] signature `_pytest.mark.structures.ParameterSet._for_parametrize(cls, argnames, argvalues, func, config, function_definition)`  [unchecked]
- [K00770] signature `_pytest.mark.structures.Mark._has_param_ids(self)`  [unchecked]
- [K00771] signature `_pytest.mark.structures.Mark.combined_with(self, other: 'Mark')`  [unchecked]
- [K00772] signature `_pytest.mark.structures.MarkDecorator.name(self)`  [unchecked]
- [K00773] signature `_pytest.mark.structures.MarkDecorator.args(self)`  [unchecked]
- [K00774] signature `_pytest.mark.structures.MarkDecorator.kwargs(self)`  [unchecked]
- [K00775] signature `_pytest.mark.structures.MarkDecorator.markname(self)`  [unchecked]
- [K00776] signature `_pytest.mark.structures.MarkDecorator.with_args(self, *args: object, **kwargs: object)`  [unchecked]
- [K00777] signature `_pytest.mark.structures.get_unpacked_marks(obj)`  [unchecked]

## 5. docs/memory/src/_pytest/mark/structures.part02.md

router: score=118.685, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/mark/structures.py)
source: `src/_pytest/mark/structures.py`

- [K00778] signature `_pytest.mark.structures.normalize_mark_list(mark_list: Iterable[Union[Mark, MarkDecorator]])`  [unchecked]
- [K00779] signature `_pytest.mark.structures.store_mark(obj, mark: Mark)`  [unchecked]
- [K00780] signature `_pytest.mark.structures.NodeKeywords.__init__(self, node)`  [unchecked]
- [K00781] signature `_pytest.mark.structures.NodeKeywords._seen(self)`  [unchecked]

Check legend: [checked: supported] was confirmed in the current source; [repaired] was rewritten from the current source; [omitted] could not be confirmed; [unchecked] and unmarked claims were not checked.
