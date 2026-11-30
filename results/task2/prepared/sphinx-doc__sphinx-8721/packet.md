# Repository memory packet

Recorded at revision a7e10c1d3600. The repository may have changed since.

## 1. docs/memory/sphinx/ext/viewcode.part01.md

router: score=168.357, authority=current-state, freshness=stale-document (covered file changed: sphinx/ext/viewcode.py)
source: `sphinx/ext/viewcode.py`

- [K02119] signature `sphinx.ext.viewcode._get_full_modname(app: Sphinx, modname: str, attribute: str)`
- [K02120] signature `sphinx.ext.viewcode.doctree_read(app: Sphinx, doctree: Node)`
- [K02121] signature `sphinx.ext.viewcode.env_merge_info(app: Sphinx, env: BuildEnvironment, docnames: Iterable[str], other: BuildEnvironment)`
- [K02122] signature `sphinx.ext.viewcode.missing_reference(app: Sphinx, env: BuildEnvironment, node: Element, contnode: Node)`
- [K02123] signature `sphinx.ext.viewcode.collect_pages(app: Sphinx)`
- [K02124] signature `sphinx.ext.viewcode.setup(app: Sphinx)`

## 2. docs/memory/sphinx/search/no.part01.md

router: score=138.658, authority=current-state, freshness=stale-document (covered file changed: sphinx/search/no.py)
source: `sphinx/search/no.py`

- [K02380] signature `sphinx.search.no.SearchNorwegian.init(self, options: Dict)`
- [K02381] signature `sphinx.search.no.SearchNorwegian.stem(self, word: str)`

## 3. docs/memory/sphinx/project.part01.md

router: score=129.496, authority=current-state, freshness=stale-document (covered file changed: sphinx/project.py)
source: `sphinx/project.py`

- [K02179] signature `sphinx.project.Project.__init__(self, srcdir, source_suffix)`
- [K02180] signature `sphinx.project.Project.restore(self, other)`
- [K02181] signature `sphinx.project.Project.discover(self, exclude_paths=[])`
- [K02182] signature `sphinx.project.Project.path2doc(self, filename)`
- [K02183] signature `sphinx.project.Project.doc2path(self, docname, basedir=True)`

## 4. docs/memory/sphinx/ext/autosummary/generate.part02.md

router: score=124.498, authority=current-state, freshness=stale-document (covered file changed: sphinx/ext/autosummary/generate.py)
source: `sphinx/ext/autosummary/generate.py`

- [K01883] signature `sphinx.ext.autosummary.generate.generate_autosummary_content(name: str, obj: Any, parent: Any, template: AutosummaryRenderer, template_name: str, imported_members: bool, app: Any, recursive: bool, context: Dict, modname: str=None, qualname: str=None)`
- [K01884] signature `sphinx.ext.autosummary.generate.generate_autosummary_docs(sources: List[str], output_dir: str=None, suffix: str='.rst', warn: Callable=None, info: Callable=None, base_path: str=None, builder: Builder=None, template_dir: str=None, imported_members: bool=False, app: Any=None, overwrite: bool=True, encoding: str='utf-8')`
- [K01885] signature `sphinx.ext.autosummary.generate.find_autosummary_in_files(filenames: List[str])`
- [K01886] signature `sphinx.ext.autosummary.generate.find_autosummary_in_docstring(name: str, module: str=None, filename: str=None)`
- [K01887] signature `sphinx.ext.autosummary.generate.find_autosummary_in_lines(lines: List[str], module: str=None, filename: str=None)`
- [K01888] signature `sphinx.ext.autosummary.generate.get_parser()`
- [K01889] signature `sphinx.ext.autosummary.generate.main(argv: List[str]=sys.argv[1:])`

## 5. docs/memory/sphinx/builders/html/__init__.part03.md

router: score=120.601, authority=current-state, freshness=stale-document (covered file changed: sphinx/builders/html/__init__.py)
source: `sphinx/builders/html/__init__.py`

- [K00219] signature `sphinx.builders.html.StandaloneHTMLBuilder.copy_image_files(self)`
- [K00220] signature `sphinx.builders.html.StandaloneHTMLBuilder.copy_download_files(self)`
- [K00221] signature `sphinx.builders.html.StandaloneHTMLBuilder.create_pygments_style_file(self)`
- [K00222] signature `sphinx.builders.html.StandaloneHTMLBuilder.copy_translation_js(self)`
- [K00223] signature `sphinx.builders.html.StandaloneHTMLBuilder.copy_stemmer_js(self)`
- [K00224] signature `sphinx.builders.html.StandaloneHTMLBuilder.copy_theme_static_files(self, context: Dict)`
- [K00225] signature `sphinx.builders.html.StandaloneHTMLBuilder.copy_html_static_files(self, context: Dict)`
- [K00226] signature `sphinx.builders.html.StandaloneHTMLBuilder.copy_html_logo(self)`
- [K00227] signature `sphinx.builders.html.StandaloneHTMLBuilder.copy_html_favicon(self)`
- [K00228] signature `sphinx.builders.html.StandaloneHTMLBuilder.copy_static_files(self)`
- [K00229] signature `sphinx.builders.html.StandaloneHTMLBuilder.copy_extra_files(self)`
- [K00230] signature `sphinx.builders.html.StandaloneHTMLBuilder.write_buildinfo(self)`
- [K00231] signature `sphinx.builders.html.StandaloneHTMLBuilder.cleanup(self)`
- [K00232] signature `sphinx.builders.html.StandaloneHTMLBuilder.post_process_images(self, doctree: Node)`
- [K00233] signature `sphinx.builders.html.StandaloneHTMLBuilder.load_indexer(self, docnames: Iterable[str])`
