# Repository memory packet

Recorded at revision 375fb52fe402. The repository may have changed since.

## 1. docs/memory/sphinx/ext/autodoc/directive.part01.md

router: score=201.463, authority=current-state, freshness=stale-document (covered file changed: sphinx/ext/autodoc/directive.py)
source: `sphinx/ext/autodoc/directive.py`

- [K01746] signature `sphinx.ext.autodoc.directive.DocumenterBridge.__init__(self, env: BuildEnvironment, reporter: Reporter, options: Options, lineno: int, state: Any=None)`
- [K01747] signature `sphinx.ext.autodoc.directive.DocumenterBridge.warn(self, msg: str)`
- [K01748] signature `sphinx.ext.autodoc.directive.process_documenter_options(documenter: 'Type[Documenter]', config: Config, options: Dict)`
- [K01749] signature `sphinx.ext.autodoc.directive.parse_generated_content(state: RSTState, content: StringList, documenter: Documenter)`
- [K01750] signature `sphinx.ext.autodoc.directive.AutodocDirective.run(self)`

## 2. docs/memory/sphinx/ext/autodoc/__init__.part01.md

router: score=166.333, authority=current-state, freshness=stale-document (covered file changed: sphinx/ext/autodoc/__init__.py)
source: `sphinx/ext/autodoc/__init__.py`

- [K01641] signature `sphinx.ext.autodoc.identity(x: Any)`
- [K01642] signature `sphinx.ext.autodoc.members_option(arg: Any)`
- [K01643] signature `sphinx.ext.autodoc.members_set_option(arg: Any)`
- [K01644] signature `sphinx.ext.autodoc.inherited_members_option(arg: Any)`
- [K01645] signature `sphinx.ext.autodoc.member_order_option(arg: Any)`
- [K01646] signature `sphinx.ext.autodoc.annotation_option(arg: Any)`
- [K01647] signature `sphinx.ext.autodoc.bool_option(arg: Any)`
- [K01648] signature `sphinx.ext.autodoc.merge_special_members_option(options: Dict)`
- [K01649] signature `sphinx.ext.autodoc.cut_lines(pre: int, post: int=0, what: str=None)`
- [K01650] signature `sphinx.ext.autodoc.between(marker: str, what: Sequence[str]=None, keepempty: bool=False, exclude: bool=False)`
- [K01651] signature `sphinx.ext.autodoc.Documenter.get_attr(self, obj: Any, name: str, *defargs: Any)`
- [K01652] signature `sphinx.ext.autodoc.Documenter.can_document_member(cls, member: Any, membername: str, isattr: bool, parent: Any)`
- [K01653] signature `sphinx.ext.autodoc.Documenter.__init__(self, directive: 'DocumenterBridge', name: str, indent: str='')`
- [K01654] signature `sphinx.ext.autodoc.Documenter.documenters(self)`
- [K01655] signature `sphinx.ext.autodoc.Documenter.add_line(self, line: str, source: str, *lineno: int)`
- [K01656] signature `sphinx.ext.autodoc.Documenter.resolve_name(self, modname: str, parents: Any, path: str, base: Any)`

## 3. docs/memory/sphinx/ext/napoleon/docstring.part01.md

router: score=165.516, authority=current-state, freshness=stale-document (covered file changed: sphinx/ext/napoleon/docstring.py)
source: `sphinx/ext/napoleon/docstring.py`

- [K01957] signature `sphinx.ext.napoleon.docstring.GoogleDocstring.__init__(self, docstring: Union[str, List[str]], config: SphinxConfig=None, app: Sphinx=None, what: str='', name: str='', obj: Any=None, options: Any=None)`
- [K01958] signature `sphinx.ext.napoleon.docstring.GoogleDocstring.lines(self)`
- [K01959] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._consume_indented_block(self, indent: int=1)`
- [K01960] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._consume_contiguous(self)`
- [K01961] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._consume_empty(self)`
- [K01962] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._consume_field(self, parse_type: bool=True, prefer_type: bool=False)`
- [K01963] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._consume_fields(self, parse_type: bool=True, prefer_type: bool=False)`
- [K01964] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._consume_inline_attribute(self)`
- [K01965] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._consume_returns_section(self)`
- [K01966] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._consume_usage_section(self)`
- [K01967] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._consume_section_header(self)`
- [K01968] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._consume_to_end(self)`
- [K01969] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._consume_to_next_section(self)`

## 4. docs/memory/sphinx/ext/napoleon/docstring.part02.md

router: score=165.516, authority=current-state, freshness=stale-document (covered file changed: sphinx/ext/napoleon/docstring.py)
source: `sphinx/ext/napoleon/docstring.py`

- [K01970] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._dedent(self, lines: List[str], full: bool=False)`
- [K01971] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._escape_args_and_kwargs(self, name: str)`
- [K01972] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._fix_field_desc(self, desc: List[str])`
- [K01973] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._format_admonition(self, admonition: str, lines: List[str])`
- [K01974] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._format_block(self, prefix: str, lines: List[str], padding: str=None)`
- [K01975] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._format_docutils_params(self, fields: List[Tuple[str, str, List[str]]], field_role: str='param', type_role: str='type')`
- [K01976] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._format_field(self, _name: str, _type: str, _desc: List[str])`
- [K01977] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._format_fields(self, field_type: str, fields: List[Tuple[str, str, List[str]]])`
- [K01978] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._get_current_indent(self, peek_ahead: int=0)`
- [K01979] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._get_indent(self, line: str)`
- [K01980] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._get_initial_indent(self, lines: List[str])`

## 5. docs/memory/sphinx/ext/napoleon/docstring.part03.md

router: score=165.516, authority=current-state, freshness=stale-document (covered file changed: sphinx/ext/napoleon/docstring.py)
source: `sphinx/ext/napoleon/docstring.py`

- [K01981] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._get_min_indent(self, lines: List[str])`
- [K01982] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._indent(self, lines: List[str], n: int=4)`
- [K01983] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._is_indented(self, line: str, indent: int=1)`
- [K01984] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._is_list(self, lines: List[str])`
- [K01985] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._is_section_header(self)`
- [K01986] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._is_section_break(self)`
- [K01987] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._load_custom_sections(self)`
- [K01988] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._parse(self)`
- [K01989] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._parse_admonition(self, admonition: str, section: str)`
- [K01990] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._parse_attribute_docstring(self)`
- [K01991] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._parse_attributes_section(self, section: str)`
- [K01992] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._parse_examples_section(self, section: str)`
- [K01993] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._parse_custom_generic_section(self, section: str)`
- [K01994] signature `sphinx.ext.napoleon.docstring.GoogleDocstring._parse_usage_section(self, section: str)`
