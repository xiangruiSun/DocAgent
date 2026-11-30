# Repository memory packet

Recorded at revision d3c91f951255. The repository may have changed since.

## 1. docs/memory/sphinx/environment/collectors/toctree.part01.md

router: score=172.566, authority=current-state, freshness=no finding
source: `sphinx/environment/collectors/toctree.py`

- [K01630] signature `sphinx.environment.collectors.toctree.TocTreeCollector.clear_doc(self, app: Sphinx, env: BuildEnvironment, docname: str)`
- [K01631] signature `sphinx.environment.collectors.toctree.TocTreeCollector.merge_other(self, app: Sphinx, env: BuildEnvironment, docnames: set[str], other: BuildEnvironment)`
- [K01632] signature `sphinx.environment.collectors.toctree.TocTreeCollector.process_doc(self, app: Sphinx, doctree: nodes.document)`
- [K01633] signature `sphinx.environment.collectors.toctree.TocTreeCollector.get_updated_docs(self, app: Sphinx, env: BuildEnvironment)`
- [K01634] signature `sphinx.environment.collectors.toctree.TocTreeCollector.assign_section_numbers(self, env: BuildEnvironment)`
- [K01635] signature `sphinx.environment.collectors.toctree.TocTreeCollector.assign_figure_numbers(self, env: BuildEnvironment)`
- [K01636] signature `sphinx.environment.collectors.toctree._make_anchor_name(ids: list[str], num_entries: list[int])`
- [K01637] signature `sphinx.environment.collectors.toctree.setup(app: Sphinx)`

## 2. docs/memory/sphinx/environment/adapters/toctree.part01.md

router: score=170.741, authority=current-state, freshness=no finding
source: `sphinx/environment/adapters/toctree.py`

- [K01596] signature `sphinx.environment.adapters.toctree.TocTree.__init__(self, env: BuildEnvironment)`
- [K01597] signature `sphinx.environment.adapters.toctree.TocTree.note(self, docname: str, toctreenode: addnodes.toctree)`
- [K01598] signature `sphinx.environment.adapters.toctree.TocTree.resolve(self, docname: str, builder: Builder, toctree: addnodes.toctree, prune: bool=True, maxdepth: int=0, titles_only: bool=False, collapse: bool=False, includehidden: bool=False)`
- [K01599] signature `sphinx.environment.adapters.toctree.TocTree.get_toctree_ancestors(self, docname: str)`
- [K01600] signature `sphinx.environment.adapters.toctree.TocTree._toctree_copy(self, node: ET, depth: int, maxdepth: int, collapse: bool)`
- [K01601] signature `sphinx.environment.adapters.toctree.TocTree.get_toc_for(self, docname: str, builder: Builder)`
- [K01602] signature `sphinx.environment.adapters.toctree.TocTree.get_toctree_for(self, docname: str, builder: Builder, collapse: bool, **kwargs: Any)`

## 3. docs/memory/sphinx/util/rst.part01.md

router: score=151.525, authority=current-state, freshness=no finding
source: `sphinx/util/rst.py`

- [K02851] signature `sphinx.util.rst.escape(text: str)`
- [K02852] signature `sphinx.util.rst.textwidth(text: str, widechars: str='WF')`
- [K02853] signature `sphinx.util.rst.heading(env: Environment, text: str, level: int=1)`
- [K02854] signature `sphinx.util.rst.default_role(docname: str, name: str)`
- [K02855] signature `sphinx.util.rst.prepend_prolog(content: StringList, prolog: str)`
- [K02856] signature `sphinx.util.rst.append_epilog(content: StringList, epilog: str)`

## 4. docs/memory/sphinx/util/docutils.part02.md

router: score=143.987, authority=current-state, freshness=no finding
source: `sphinx/util/docutils.py`

- [K02627] signature `sphinx.util.docutils.CustomReSTDispatcher.role(self, role_name: str, language_module: ModuleType, lineno: int, reporter: Reporter)`
- [K02628] signature `sphinx.util.docutils.sphinx_domains.__init__(self, env: BuildEnvironment)`
- [K02629] signature `sphinx.util.docutils.sphinx_domains.lookup_domain_element(self, type: str, name: str)`
- [K02630] signature `sphinx.util.docutils.sphinx_domains.directive(self, directive_name: str, language_module: ModuleType, document: nodes.document)`
- [K02631] signature `sphinx.util.docutils.sphinx_domains.role(self, role_name: str, language_module: ModuleType, lineno: int, reporter: Reporter)`
- [K02632] signature `sphinx.util.docutils.WarningStream.write(self, text: str)`
- [K02633] signature `sphinx.util.docutils.LoggingReporter.from_reporter(cls, reporter: Reporter)`
- [K02634] signature `sphinx.util.docutils.LoggingReporter.__init__(self, source: str, report_level: int=Reporter.WARNING_LEVEL, halt_level: int=Reporter.SEVERE_LEVEL, debug: bool=False, error_handler: str='backslashreplace')`
- [K02635] signature `sphinx.util.docutils.NullReporter.__init__(self)`
- [K02636] signature `sphinx.util.docutils.switch_source_input(state: State, content: StringList)`
- [K02637] signature `sphinx.util.docutils.SphinxFileOutput.__init__(self, **kwargs: Any)`
- [K02638] signature `sphinx.util.docutils.SphinxFileOutput.write(self, data: str)`
- [K02639] signature `sphinx.util.docutils.SphinxDirective.env(self)`

## 5. docs/memory/sphinx/util/display.part01.md

router: score=141.171, authority=current-state, freshness=no finding
source: `sphinx/util/display.py`

- [K02590] signature `sphinx.util.display.display_chunk(chunk: Any)`
- [K02591] signature `sphinx.util.display.status_iterator(iterable: Iterable[T], summary: str, color: str='darkgreen', length: int=0, verbosity: int=0, stringify_func: Callable[[Any], str]=display_chunk)`
- [K02592] signature `sphinx.util.display.progress_message.__init__(self, message: str)`
