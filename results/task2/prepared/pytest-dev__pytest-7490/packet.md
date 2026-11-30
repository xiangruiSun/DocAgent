# Repository memory packet

Recorded at revision ab6dacf1d1e1. The repository may have changed since.

## 1. docs/memory/src/_pytest/_io/wcwidth.part01.md

router: score=114.588, authority=current-state, freshness=no finding
source: `src/_pytest/_io/wcwidth.py`

- [K00104] signature `_pytest._io.wcwidth.wcwidth(c: str)`
- [K00105] signature `_pytest._io.wcwidth.wcswidth(s: str)`

## 2. docs/memory/src/_pytest/mark/__init__.part01.md

router: score=109.764, authority=current-state, freshness=no finding
source: `src/_pytest/mark/__init__.py`

- [K00746] signature `_pytest.mark.param(*values: object, marks: 'Union[MarkDecorator, typing.Collection[Union[MarkDecorator, Mark]]]'=(), id: Optional[str]=None)`
- [K00747] signature `_pytest.mark.pytest_addoption(parser: Parser)`
- [K00748] signature `_pytest.mark.pytest_cmdline_main(config: Config)`
- [K00749] signature `_pytest.mark.KeywordMatcher.from_item(cls, item: 'Item')`
- [K00750] signature `_pytest.mark.deselect_by_keyword(items: 'List[Item]', config: Config)`
- [K00751] signature `_pytest.mark.MarkMatcher.from_item(cls, item)`
- [K00752] signature `_pytest.mark.deselect_by_mark(items: 'List[Item]', config: Config)`
- [K00753] signature `_pytest.mark.pytest_collection_modifyitems(items: 'List[Item]', config: Config)`
- [K00754] signature `_pytest.mark.pytest_configure(config: Config)`
- [K00755] signature `_pytest.mark.pytest_unconfigure(config: Config)`

## 3. docs/memory/src/_pytest/mark/structures.part01.md

router: score=109.764, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/mark/structures.py)
source: `src/_pytest/mark/structures.py`

- [K00780] default `_pytest.mark.structures.EMPTY_PARAMETERSET_OPTION = 'empty_parameter_set_mark'`
- [K00781] signature `_pytest.mark.structures.istestfunc(func)`
- [K00782] signature `_pytest.mark.structures.get_empty_parameterset_mark(config: Config, argnames: Sequence[str], func)`
- [K00783] signature `_pytest.mark.structures.ParameterSet.param(cls, *values: object, marks: 'Union[MarkDecorator, typing.Collection[Union[MarkDecorator, Mark]]]'=(), id: Optional[str]=None)`
- [K00784] signature `_pytest.mark.structures.ParameterSet.extract_from(cls, parameterset: Union['ParameterSet', Sequence[object], object], force_tuple: bool=False)`
- [K00785] signature `_pytest.mark.structures.ParameterSet._parse_parametrize_args(argnames: Union[str, List[str], Tuple[str, ...]], argvalues: Iterable[Union['ParameterSet', Sequence[object], object]], *args, **kwargs)`
- [K00786] signature `_pytest.mark.structures.ParameterSet._parse_parametrize_parameters(argvalues: Iterable[Union['ParameterSet', Sequence[object], object]], force_tuple: bool)`
- [K00787] signature `_pytest.mark.structures.ParameterSet._for_parametrize(cls, argnames: Union[str, List[str], Tuple[str, ...]], argvalues: Iterable[Union['ParameterSet', Sequence[object], object]], func, config: Config, function_definition: 'FunctionDefinition')`
- [K00788] signature `_pytest.mark.structures.Mark._has_param_ids(self)`
- [K00789] signature `_pytest.mark.structures.Mark.combined_with(self, other: 'Mark')`

## 4. docs/memory/src/pytest/collect.part01.md

router: score=107.657, authority=current-state, freshness=stale-document (covered file changed: src/pytest/collect.py)
source: `src/pytest/collect.py`

- [K01314] signature `pytest.collect.FakeCollectModule.__init__(self)`

## 5. docs/memory/src/_pytest/mark/structures.part02.md

router: score=106.075, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/mark/structures.py)
source: `src/_pytest/mark/structures.py`

- [K00790] signature `_pytest.mark.structures.MarkDecorator.name(self)`
- [K00791] signature `_pytest.mark.structures.MarkDecorator.args(self)`
- [K00792] signature `_pytest.mark.structures.MarkDecorator.kwargs(self)`
- [K00793] signature `_pytest.mark.structures.MarkDecorator.markname(self)`
- [K00794] signature `_pytest.mark.structures.MarkDecorator.with_args(self, *args: object, **kwargs: object)`
- [K00795] signature `_pytest.mark.structures.get_unpacked_marks(obj)`
- [K00796] signature `_pytest.mark.structures.normalize_mark_list(mark_list: Iterable[Union[Mark, MarkDecorator]])`
- [K00797] signature `_pytest.mark.structures.store_mark(obj, mark: Mark)`
- [K00798] signature `_pytest.mark.structures.NodeKeywords.__init__(self, node)`
- [K00799] signature `_pytest.mark.structures.NodeKeywords._seen(self)`
