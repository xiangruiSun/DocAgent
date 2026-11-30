# Repository memory packet

Recorded at revision ced125ad153b. The repository may have changed since.

## 1. docs/memory/src/_pytest/skipping.part01.md

router: score=127.928, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/skipping.py)
source: `src/_pytest/skipping.py`

- [K01229] signature `_pytest.skipping.pytest_addoption(parser: Parser)`
- [K01230] signature `_pytest.skipping.pytest_configure(config: Config)`
- [K01231] signature `_pytest.skipping.evaluate_condition(item: Item, mark: Mark, condition: object)`
- [K01232] signature `_pytest.skipping.evaluate_skip_marks(item: Item)`
- [K01233] signature `_pytest.skipping.evaluate_xfail_marks(item: Item)`
- [K01234] signature `_pytest.skipping.pytest_runtest_setup(item: Item)`
- [K01235] signature `_pytest.skipping.pytest_runtest_call(item: Item)`
- [K01236] signature `_pytest.skipping.pytest_runtest_makereport(item: Item, call: CallInfo[None])`
- [K01237] signature `_pytest.skipping.pytest_report_teststatus(report: BaseReport)`

## 2. docs/memory/src/pytest/collect.part01.md

router: score=113.69, authority=current-state, freshness=no finding
source: `src/pytest/collect.py`

- [K01391] signature `pytest.collect.FakeCollectModule.__init__(self)`

## 3. docs/memory/src/_pytest/mark/expression.part01.md

router: score=110.657, authority=current-state, freshness=no finding
source: `src/_pytest/mark/expression.py`

- [K00783] signature `_pytest.mark.expression.ParseError.__init__(self, column: int, message: str)`
- [K00784] signature `_pytest.mark.expression.Scanner.__init__(self, input: str)`
- [K00785] signature `_pytest.mark.expression.Scanner.lex(self, input: str)`
- [K00786] signature `_pytest.mark.expression.Scanner.accept(self, type: TokenType, *, reject: bool=False)`
- [K00787] signature `_pytest.mark.expression.Scanner.reject(self, expected: Sequence[TokenType])`
- [K00788] default `_pytest.mark.expression.IDENT_PREFIX = '$'`
- [K00789] signature `_pytest.mark.expression.expression(s: Scanner)`
- [K00790] signature `_pytest.mark.expression.expr(s: Scanner)`
- [K00791] signature `_pytest.mark.expression.and_expr(s: Scanner)`
- [K00792] signature `_pytest.mark.expression.not_expr(s: Scanner)`
- [K00793] signature `_pytest.mark.expression.MatcherAdapter.__init__(self, matcher: Callable[[str], bool])`
- [K00794] signature `_pytest.mark.expression.Expression.__init__(self, code: types.CodeType)`
- [K00795] signature `_pytest.mark.expression.Expression.compile(self, input: str)`
- [K00796] signature `_pytest.mark.expression.Expression.evaluate(self, matcher: Callable[[str], bool])`

## 4. docs/memory/src/_pytest/mark/__init__.part01.md

router: score=106.759, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/mark/__init__.py)
source: `src/_pytest/mark/__init__.py`

- [K00773] signature `_pytest.mark.param(*values: object, marks: Union[MarkDecorator, Collection[Union[MarkDecorator, Mark]]]=(), id: Optional[str]=None)`
- [K00774] signature `_pytest.mark.pytest_addoption(parser: Parser)`
- [K00775] signature `_pytest.mark.pytest_cmdline_main(config: Config)`
- [K00776] signature `_pytest.mark.KeywordMatcher.from_item(cls, item: 'Item')`
- [K00777] signature `_pytest.mark.deselect_by_keyword(items: 'List[Item]', config: Config)`
- [K00778] signature `_pytest.mark.MarkMatcher.from_item(cls, item)`
- [K00779] signature `_pytest.mark.deselect_by_mark(items: 'List[Item]', config: Config)`
- [K00780] signature `_pytest.mark.pytest_collection_modifyitems(items: 'List[Item]', config: Config)`
- [K00781] signature `_pytest.mark.pytest_configure(config: Config)`
- [K00782] signature `_pytest.mark.pytest_unconfigure(config: Config)`

## 5. docs/memory/src/_pytest/mark/structures.part01.md

router: score=106.759, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/mark/structures.py)
source: `src/_pytest/mark/structures.py`

- [K00797] default `_pytest.mark.structures.EMPTY_PARAMETERSET_OPTION = 'empty_parameter_set_mark'`
- [K00798] signature `_pytest.mark.structures.istestfunc(func)`
- [K00799] signature `_pytest.mark.structures.get_empty_parameterset_mark(config: Config, argnames: Sequence[str], func)`
- [K00800] signature `_pytest.mark.structures.ParameterSet.param(cls, *values: object, marks: Union['MarkDecorator', Collection[Union['MarkDecorator', 'Mark']]]=(), id: Optional[str]=None)`
- [K00801] signature `_pytest.mark.structures.ParameterSet.extract_from(cls, parameterset: Union['ParameterSet', Sequence[object], object], force_tuple: bool=False)`
- [K00802] signature `_pytest.mark.structures.ParameterSet._parse_parametrize_args(argnames: Union[str, List[str], Tuple[str, ...]], argvalues: Iterable[Union['ParameterSet', Sequence[object], object]], *args, **kwargs)`
- [K00803] signature `_pytest.mark.structures.ParameterSet._parse_parametrize_parameters(argvalues: Iterable[Union['ParameterSet', Sequence[object], object]], force_tuple: bool)`
- [K00804] signature `_pytest.mark.structures.ParameterSet._for_parametrize(cls, argnames: Union[str, List[str], Tuple[str, ...]], argvalues: Iterable[Union['ParameterSet', Sequence[object], object]], func, config: Config, nodeid: str)`
