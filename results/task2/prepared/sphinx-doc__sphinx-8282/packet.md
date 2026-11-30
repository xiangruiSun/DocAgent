# Repository memory packet

Recorded at revision 054dc5d5df73. The repository may have changed since.

## 1. docs/memory/sphinx/ext/autodoc/typehints.part01.md

router: score=214.851, authority=current-state, freshness=no finding
source: `sphinx/ext/autodoc/typehints.py`

- [K01798] signature `sphinx.ext.autodoc.typehints.record_typehints(app: Sphinx, objtype: str, name: str, obj: Any, options: Dict, args: str, retann: str)`
- [K01799] signature `sphinx.ext.autodoc.typehints.merge_typehints(app: Sphinx, domain: str, objtype: str, contentnode: Element)`
- [K01800] signature `sphinx.ext.autodoc.typehints.insert_field_list(node: Element)`
- [K01801] signature `sphinx.ext.autodoc.typehints.modify_field_list(node: nodes.field_list, annotations: Dict[str, str])`
- [K01802] signature `sphinx.ext.autodoc.typehints.setup(app: Sphinx)`

## 2. docs/memory/sphinx/ext/autodoc/__init__.part02.md

router: score=163.201, authority=current-state, freshness=stale-document (covered file changed: sphinx/ext/autodoc/__init__.py)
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

## 3. docs/memory/sphinx/ext/autodoc/__init__.part01.md

router: score=156.962, authority=current-state, freshness=stale-document (covered file changed: sphinx/ext/autodoc/__init__.py)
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

## 4. docs/memory/sphinx/ext/autodoc/__init__.part04.md

router: score=156.962, authority=current-state, freshness=stale-document (covered file changed: sphinx/ext/autodoc/__init__.py)
source: `sphinx/ext/autodoc/__init__.py`

- [K01701] signature `sphinx.ext.autodoc.ClassLevelDocumenter.resolve_name(self, modname: str, parents: Any, path: str, base: Any)`
- [K01702] signature `sphinx.ext.autodoc.DocstringSignatureMixin._find_signature(self, encoding: str=None)`
- [K01703] signature `sphinx.ext.autodoc.DocstringSignatureMixin.get_doc(self, encoding: str=None, ignore: int=None)`
- [K01704] signature `sphinx.ext.autodoc.DocstringSignatureMixin.format_signature(self, **kwargs: Any)`
- [K01705] signature `sphinx.ext.autodoc.DocstringStripSignatureMixin.format_signature(self, **kwargs: Any)`
- [K01706] signature `sphinx.ext.autodoc.FunctionDocumenter.can_document_member(cls, member: Any, membername: str, isattr: bool, parent: Any)`
- [K01707] signature `sphinx.ext.autodoc.FunctionDocumenter.format_args(self, **kwargs: Any)`
- [K01708] signature `sphinx.ext.autodoc.FunctionDocumenter.document_members(self, all_members: bool=False)`
- [K01709] signature `sphinx.ext.autodoc.FunctionDocumenter.add_directive_header(self, sig: str)`
- [K01710] signature `sphinx.ext.autodoc.FunctionDocumenter.format_signature(self, **kwargs: Any)`
- [K01711] signature `sphinx.ext.autodoc.FunctionDocumenter.annotate_to_first_argument(self, func: Callable, typ: Type)`
- [K01712] signature `sphinx.ext.autodoc.DecoratorDocumenter.format_args(self, **kwargs: Any)`
- [K01713] signature `sphinx.ext.autodoc.ClassDocumenter.__init__(self, *args: Any)`

## 5. docs/memory/sphinx/ext/autodoc/__init__.part05.md

router: score=156.962, authority=current-state, freshness=stale-document (covered file changed: sphinx/ext/autodoc/__init__.py)
source: `sphinx/ext/autodoc/__init__.py`

- [K01714] signature `sphinx.ext.autodoc.ClassDocumenter.can_document_member(cls, member: Any, membername: str, isattr: bool, parent: Any)`
- [K01715] signature `sphinx.ext.autodoc.ClassDocumenter.import_object(self, raiseerror: bool=False)`
- [K01716] signature `sphinx.ext.autodoc.ClassDocumenter._get_signature(self)`
- [K01717] signature `sphinx.ext.autodoc.ClassDocumenter.format_args(self, **kwargs: Any)`
- [K01718] signature `sphinx.ext.autodoc.ClassDocumenter.format_signature(self, **kwargs: Any)`
- [K01719] signature `sphinx.ext.autodoc.ClassDocumenter.add_directive_header(self, sig: str)`
- [K01720] signature `sphinx.ext.autodoc.ClassDocumenter.get_doc(self, encoding: str=None, ignore: int=None)`
- [K01721] signature `sphinx.ext.autodoc.ClassDocumenter.add_content(self, more_content: Any, no_docstring: bool=False)`
- [K01722] signature `sphinx.ext.autodoc.ClassDocumenter.document_members(self, all_members: bool=False)`
- [K01723] signature `sphinx.ext.autodoc.ClassDocumenter.generate(self, more_content: Any=None, real_modname: str=None, check_module: bool=False, all_members: bool=False)`
- [K01724] signature `sphinx.ext.autodoc.ExceptionDocumenter.can_document_member(cls, member: Any, membername: str, isattr: bool, parent: Any)`
- [K01725] signature `sphinx.ext.autodoc.DataDocumenter.can_document_member(cls, member: Any, membername: str, isattr: bool, parent: Any)`
- [K01726] signature `sphinx.ext.autodoc.DataDocumenter.add_directive_header(self, sig: str)`
