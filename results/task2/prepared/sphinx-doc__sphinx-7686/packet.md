# Repository memory packet

Recorded at revision 44da84c910cf. The repository may have changed since.

## 1. docs/memory/sphinx/ext/autosummary/generate.part01.md

router: score=192.465, authority=current-state, freshness=stale-document (covered file changed: sphinx/ext/autosummary/generate.py)
source: `sphinx/ext/autosummary/generate.py`

- [K01770] signature `sphinx.ext.autosummary.generate.DummyApplication.__init__(self)`
- [K01771] signature `sphinx.ext.autosummary.generate.DummyApplication.emit_firstresult(self, *args: Any)`
- [K01772] signature `sphinx.ext.autosummary.generate.setup_documenters(app: Any)`
- [K01773] signature `sphinx.ext.autosummary.generate._simple_info(msg: str)`
- [K01774] signature `sphinx.ext.autosummary.generate._simple_warn(msg: str)`
- [K01775] signature `sphinx.ext.autosummary.generate._underline(title: str, line: str='=')`
- [K01776] signature `sphinx.ext.autosummary.generate.AutosummaryRenderer.__init__(self, builder: Builder, template_dir: str)`
- [K01777] signature `sphinx.ext.autosummary.generate.AutosummaryRenderer.exists(self, template_name: str)`
- [K01778] signature `sphinx.ext.autosummary.generate.AutosummaryRenderer.render(self, template_name: str, context: Dict)`
- [K01779] signature `sphinx.ext.autosummary.generate.generate_autosummary_content(name: str, obj: Any, parent: Any, template: AutosummaryRenderer, template_name: str, imported_members: bool, app: Any)`
- [K01780] signature `sphinx.ext.autosummary.generate.generate_autosummary_docs(sources: List[str], output_dir: str=None, suffix: str='.rst', warn: Callable=None, info: Callable=None, base_path: str=None, builder: Builder=None, template_dir: str=None, imported_members: bool=False, app: Any=None, overwrite: bool=True)`

## 2. docs/memory/sphinx/environment/adapters/toctree.part01.md

router: score=179.872, authority=current-state, freshness=no finding
source: `sphinx/environment/adapters/toctree.py`

- [K01545] signature `sphinx.environment.adapters.toctree.TocTree.__init__(self, env: 'BuildEnvironment')`
- [K01546] signature `sphinx.environment.adapters.toctree.TocTree.note(self, docname: str, toctreenode: addnodes.toctree)`
- [K01547] signature `sphinx.environment.adapters.toctree.TocTree.resolve(self, docname: str, builder: 'Builder', toctree: addnodes.toctree, prune: bool=True, maxdepth: int=0, titles_only: bool=False, collapse: bool=False, includehidden: bool=False)`
- [K01548] signature `sphinx.environment.adapters.toctree.TocTree.get_toctree_ancestors(self, docname: str)`
- [K01549] signature `sphinx.environment.adapters.toctree.TocTree._toctree_prune(self, node: Element, depth: int, maxdepth: int, collapse: bool=False)`
- [K01550] signature `sphinx.environment.adapters.toctree.TocTree.get_toc_for(self, docname: str, builder: 'Builder')`
- [K01551] signature `sphinx.environment.adapters.toctree.TocTree.get_toctree_for(self, docname: str, builder: 'Builder', collapse: bool, **kwargs: Any)`

## 3. docs/memory/sphinx/environment/collectors/toctree.part01.md

router: score=173.291, authority=current-state, freshness=no finding
source: `sphinx/environment/collectors/toctree.py`

- [K01584] signature `sphinx.environment.collectors.toctree.TocTreeCollector.clear_doc(self, app: Sphinx, env: BuildEnvironment, docname: str)`
- [K01585] signature `sphinx.environment.collectors.toctree.TocTreeCollector.merge_other(self, app: Sphinx, env: BuildEnvironment, docnames: Set[str], other: BuildEnvironment)`
- [K01586] signature `sphinx.environment.collectors.toctree.TocTreeCollector.process_doc(self, app: Sphinx, doctree: nodes.document)`
- [K01587] signature `sphinx.environment.collectors.toctree.TocTreeCollector.get_updated_docs(self, app: Sphinx, env: BuildEnvironment)`
- [K01588] signature `sphinx.environment.collectors.toctree.TocTreeCollector.assign_section_numbers(self, env: BuildEnvironment)`
- [K01589] signature `sphinx.environment.collectors.toctree.TocTreeCollector.assign_figure_numbers(self, env: BuildEnvironment)`
- [K01590] signature `sphinx.environment.collectors.toctree.setup(app: Sphinx)`

## 4. docs/memory/sphinx/ext/autosummary/__init__.part01.md

router: score=170.058, authority=current-state, freshness=stale-document (covered file changed: sphinx/ext/autosummary/__init__.py)
source: `sphinx/ext/autosummary/__init__.py`

- [K01745] signature `sphinx.ext.autosummary.process_autosummary_toc(app: Sphinx, doctree: nodes.document)`
- [K01746] signature `sphinx.ext.autosummary.autosummary_toc_visit_html(self: nodes.NodeVisitor, node: autosummary_toc)`
- [K01747] signature `sphinx.ext.autosummary.autosummary_noop(self: nodes.NodeVisitor, node: Node)`
- [K01748] signature `sphinx.ext.autosummary.autosummary_table_visit_html(self: HTMLTranslator, node: autosummary_table)`
- [K01749] signature `sphinx.ext.autosummary.FakeDirective.__init__(self)`
- [K01750] signature `sphinx.ext.autosummary.get_documenter(app: Sphinx, obj: Any, parent: Any)`
- [K01751] signature `sphinx.ext.autosummary.Autosummary.run(self)`
- [K01752] signature `sphinx.ext.autosummary.Autosummary.get_items(self, names: List[str])`
- [K01753] signature `sphinx.ext.autosummary.Autosummary.get_table(self, items: List[Tuple[str, str, str, str]])`
- [K01754] signature `sphinx.ext.autosummary.Autosummary.warn(self, msg: str)`
- [K01755] signature `sphinx.ext.autosummary.Autosummary.genopt(self)`
- [K01756] signature `sphinx.ext.autosummary.Autosummary.warnings(self)`
- [K01757] signature `sphinx.ext.autosummary.Autosummary.result(self)`
- [K01758] signature `sphinx.ext.autosummary.strip_arg_typehint(s: str)`
- [K01759] signature `sphinx.ext.autosummary.mangle_signature(sig: str, max_chars: int=30)`
- [K01760] signature `sphinx.ext.autosummary.extract_summary(doc: List[str], document: Any)`

## 5. docs/memory/sphinx/ext/autosummary/generate.part02.md

router: score=169.499, authority=current-state, freshness=stale-document (covered file changed: sphinx/ext/autosummary/generate.py)
source: `sphinx/ext/autosummary/generate.py`

- [K01781] signature `sphinx.ext.autosummary.generate.find_autosummary_in_files(filenames: List[str])`
- [K01782] signature `sphinx.ext.autosummary.generate.find_autosummary_in_docstring(name: str, module: str=None, filename: str=None)`
- [K01783] signature `sphinx.ext.autosummary.generate.find_autosummary_in_lines(lines: List[str], module: str=None, filename: str=None)`
- [K01784] signature `sphinx.ext.autosummary.generate.get_parser()`
- [K01785] signature `sphinx.ext.autosummary.generate.main(argv: List[str]=sys.argv[1:])`
