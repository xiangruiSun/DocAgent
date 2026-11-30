# Repository memory packet

Recorded at revision 0476e1cea93b. The repository may have changed since.

## 1. docs/memory/sphinx/ext/autodoc/__init__.part02.md

router: score=158.699, authority=current-state, freshness=stale-document (covered file changed: sphinx/ext/autodoc/__init__.py)
source: `sphinx/ext/autodoc/__init__.py`

- [K01673] signature `sphinx.ext.autodoc.Documenter.resolve_name(self, modname: str, parents: Any, path: str, base: Any)`
- [K01674] signature `sphinx.ext.autodoc.Documenter.parse_name(self)`
- [K01675] signature `sphinx.ext.autodoc.Documenter.import_object(self, raiseerror: bool=False)`
- [K01676] signature `sphinx.ext.autodoc.Documenter.get_real_modname(self)`
- [K01677] signature `sphinx.ext.autodoc.Documenter.check_module(self)`
- [K01678] signature `sphinx.ext.autodoc.Documenter.format_args(self, **kwargs: Any)`
- [K01679] signature `sphinx.ext.autodoc.Documenter.format_name(self)`
- [K01680] signature `sphinx.ext.autodoc.Documenter._call_format_args(self, **kwargs: Any)`
- [K01681] signature `sphinx.ext.autodoc.Documenter.format_signature(self, **kwargs: Any)`
- [K01682] signature `sphinx.ext.autodoc.Documenter.add_directive_header(self, sig: str)`
- [K01683] signature `sphinx.ext.autodoc.Documenter.get_doc(self, encoding: str=None, ignore: int=None)`
- [K01684] signature `sphinx.ext.autodoc.Documenter.process_doc(self, docstrings: List[List[str]])`
- [K01685] signature `sphinx.ext.autodoc.Documenter.get_sourcename(self)`
- [K01686] signature `sphinx.ext.autodoc.Documenter.add_content(self, more_content: Any, no_docstring: bool=False)`
- [K01687] signature `sphinx.ext.autodoc.Documenter.get_object_members(self, want_all: bool)`
- [K01688] signature `sphinx.ext.autodoc.Documenter.filter_members(self, members: List[Tuple[str, Any]], want_all: bool)`

## 2. docs/memory/sphinx/ext/autodoc/typehints.part01.md

router: score=158.699, authority=current-state, freshness=stale-document (covered file changed: sphinx/ext/autodoc/typehints.py)
source: `sphinx/ext/autodoc/typehints.py`

- [K01801] signature `sphinx.ext.autodoc.typehints.record_typehints(app: Sphinx, objtype: str, name: str, obj: Any, options: Dict, args: str, retann: str)`
- [K01802] signature `sphinx.ext.autodoc.typehints.merge_typehints(app: Sphinx, domain: str, objtype: str, contentnode: Element)`
- [K01803] signature `sphinx.ext.autodoc.typehints.insert_field_list(node: Element)`
- [K01804] signature `sphinx.ext.autodoc.typehints.modify_field_list(node: nodes.field_list, annotations: Dict[str, str])`
- [K01805] signature `sphinx.ext.autodoc.typehints.setup(app: Sphinx)`

## 3. docs/memory/sphinx/ext/autodoc/mock.part01.md

router: score=158.006, authority=current-state, freshness=no finding
source: `sphinx/ext/autodoc/mock.py`

- [K01786] signature `sphinx.ext.autodoc.mock._MockObject.__init__(self, *args: Any, **kwargs: Any)`
- [K01787] signature `sphinx.ext.autodoc.mock._make_subclass(name: str, module: str, superclass: Any=_MockObject, attributes: Any=None)`
- [K01788] signature `sphinx.ext.autodoc.mock._MockModule.__init__(self, name: str)`
- [K01789] signature `sphinx.ext.autodoc.mock.MockLoader.__init__(self, finder: 'MockFinder')`
- [K01790] signature `sphinx.ext.autodoc.mock.MockLoader.create_module(self, spec: ModuleSpec)`
- [K01791] signature `sphinx.ext.autodoc.mock.MockLoader.exec_module(self, module: ModuleType)`
- [K01792] signature `sphinx.ext.autodoc.mock.MockFinder.__init__(self, modnames: List[str])`
- [K01793] signature `sphinx.ext.autodoc.mock.MockFinder.find_spec(self, fullname: str, path: Sequence[Union[bytes, str]], target: ModuleType=None)`
- [K01794] signature `sphinx.ext.autodoc.mock.MockFinder.invalidate_caches(self)`
- [K01795] signature `sphinx.ext.autodoc.mock.mock(modnames: List[str])`

## 4. docs/memory/sphinx/ext/autodoc/__init__.part01.md

router: score=152.46, authority=current-state, freshness=stale-document (covered file changed: sphinx/ext/autodoc/__init__.py)
source: `sphinx/ext/autodoc/__init__.py`

- [K01656] signature `sphinx.ext.autodoc.identity(x: Any)`
- [K01657] signature `sphinx.ext.autodoc.members_option(arg: Any)`
- [K01658] signature `sphinx.ext.autodoc.members_set_option(arg: Any)`
- [K01659] signature `sphinx.ext.autodoc.exclude_members_option(arg: Any)`
- [K01660] signature `sphinx.ext.autodoc.inherited_members_option(arg: Any)`
- [K01661] signature `sphinx.ext.autodoc.member_order_option(arg: Any)`
- [K01662] signature `sphinx.ext.autodoc.annotation_option(arg: Any)`
- [K01663] signature `sphinx.ext.autodoc.bool_option(arg: Any)`
- [K01664] signature `sphinx.ext.autodoc.merge_special_members_option(options: Dict)`
- [K01665] signature `sphinx.ext.autodoc.merge_members_option(options: Dict)`
- [K01666] signature `sphinx.ext.autodoc.cut_lines(pre: int, post: int=0, what: str=None)`
- [K01667] signature `sphinx.ext.autodoc.between(marker: str, what: Sequence[str]=None, keepempty: bool=False, exclude: bool=False)`
- [K01668] signature `sphinx.ext.autodoc.Documenter.get_attr(self, obj: Any, name: str, *defargs: Any)`
- [K01669] signature `sphinx.ext.autodoc.Documenter.can_document_member(cls, member: Any, membername: str, isattr: bool, parent: Any)`
- [K01670] signature `sphinx.ext.autodoc.Documenter.__init__(self, directive: 'DocumenterBridge', name: str, indent: str='')`
- [K01671] signature `sphinx.ext.autodoc.Documenter.documenters(self)`
- [K01672] signature `sphinx.ext.autodoc.Documenter.add_line(self, line: str, source: str, *lineno: int)`

## 5. docs/memory/sphinx/ext/autodoc/__init__.part03.md

router: score=152.46, authority=current-state, freshness=stale-document (covered file changed: sphinx/ext/autodoc/__init__.py)
source: `sphinx/ext/autodoc/__init__.py`

- [K01689] signature `sphinx.ext.autodoc.Documenter.document_members(self, all_members: bool=False)`
- [K01690] signature `sphinx.ext.autodoc.Documenter.sort_members(self, documenters: List[Tuple['Documenter', bool]], order: str)`
- [K01691] signature `sphinx.ext.autodoc.Documenter.generate(self, more_content: Any=None, real_modname: str=None, check_module: bool=False, all_members: bool=False)`
- [K01692] signature `sphinx.ext.autodoc.ModuleDocumenter.__init__(self, *args: Any)`
- [K01693] signature `sphinx.ext.autodoc.ModuleDocumenter.can_document_member(cls, member: Any, membername: str, isattr: bool, parent: Any)`
- [K01694] signature `sphinx.ext.autodoc.ModuleDocumenter.resolve_name(self, modname: str, parents: Any, path: str, base: Any)`
- [K01695] signature `sphinx.ext.autodoc.ModuleDocumenter.parse_name(self)`
- [K01696] signature `sphinx.ext.autodoc.ModuleDocumenter.import_object(self, raiseerror: bool=False)`
- [K01697] signature `sphinx.ext.autodoc.ModuleDocumenter.add_directive_header(self, sig: str)`
- [K01698] signature `sphinx.ext.autodoc.ModuleDocumenter.get_object_members(self, want_all: bool)`
- [K01699] signature `sphinx.ext.autodoc.ModuleDocumenter.sort_members(self, documenters: List[Tuple['Documenter', bool]], order: str)`
- [K01700] signature `sphinx.ext.autodoc.ModuleLevelDocumenter.resolve_name(self, modname: str, parents: Any, path: str, base: Any)`
