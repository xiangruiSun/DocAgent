# Repository memory packet

Recorded at revision 66e55a02d125. The repository may have changed since.

## 1. docs/memory/sphinx/domains/index.part01.md

router: score=116.385, authority=current-state, freshness=no finding
source: `sphinx/domains/index.py`

- [K01354] signature `sphinx.domains.index.IndexDomain.entries(self)`
- [K01355] signature `sphinx.domains.index.IndexDomain.clear_doc(self, docname: str)`
- [K01356] signature `sphinx.domains.index.IndexDomain.merge_domaindata(self, docnames: Iterable[str], otherdata: Dict)`
- [K01357] signature `sphinx.domains.index.IndexDomain.process_doc(self, env: BuildEnvironment, docname: str, document: Node)`
- [K01358] signature `sphinx.domains.index.IndexDirective.run(self)`
- [K01359] signature `sphinx.domains.index.IndexRole.run(self)`
- [K01360] signature `sphinx.domains.index.setup(app: 'Sphinx')`

## 2. docs/memory/sphinx/builders/html/__init__.part04.md

router: score=106.688, authority=current-state, freshness=stale-document (covered file changed: sphinx/builders/html/__init__.py)
source: `sphinx/builders/html/__init__.py`

- [K00233] signature `sphinx.builders.html.StandaloneHTMLBuilder.index_page(self, pagename: str, doctree: nodes.document, title: str)`
- [K00234] signature `sphinx.builders.html.StandaloneHTMLBuilder._get_local_toctree(self, docname: str, collapse: bool=True, **kwargs: Any)`
- [K00235] signature `sphinx.builders.html.StandaloneHTMLBuilder.get_outfilename(self, pagename: str)`
- [K00236] signature `sphinx.builders.html.StandaloneHTMLBuilder.add_sidebars(self, pagename: str, ctx: Dict)`
- [K00237] signature `sphinx.builders.html.StandaloneHTMLBuilder.get_target_uri(self, docname: str, typ: str=None)`
- [K00238] signature `sphinx.builders.html.StandaloneHTMLBuilder.handle_page(self, pagename: str, addctx: Dict, templatename: str='page.html', outfilename: str=None, event_arg: Any=None)`
- [K00239] signature `sphinx.builders.html.StandaloneHTMLBuilder.update_page_context(self, pagename: str, templatename: str, ctx: Dict, event_arg: Any)`
- [K00240] signature `sphinx.builders.html.StandaloneHTMLBuilder.handle_finish(self)`
- [K00241] signature `sphinx.builders.html.StandaloneHTMLBuilder.dump_inventory(self)`
- [K00242] signature `sphinx.builders.html.StandaloneHTMLBuilder.dump_search_index(self)`
- [K00243] signature `sphinx.builders.html.convert_html_css_files(app: Sphinx, config: Config)`
- [K00244] signature `sphinx.builders.html.convert_html_js_files(app: Sphinx, config: Config)`

## 3. docs/memory/sphinx/builders/html/__init__.part01.md

router: score=100.857, authority=current-state, freshness=stale-document (covered file changed: sphinx/builders/html/__init__.py)
source: `sphinx/builders/html/__init__.py`

- [K00187] default `sphinx.builders.html.INVENTORY_FILENAME = 'objects.inv'`
- [K00188] signature `sphinx.builders.html.get_stable_hash(obj: Any)`
- [K00189] signature `sphinx.builders.html.BuildInfo.load(cls, f: IO)`
- [K00190] signature `sphinx.builders.html.BuildInfo.__init__(self, config: Config=None, tags: Tags=None, config_categories: List[str]=[])`
- [K00191] signature `sphinx.builders.html.BuildInfo.dump(self, f: IO)`
- [K00192] signature `sphinx.builders.html.StandaloneHTMLBuilder.__init__(self, app: Sphinx)`
- [K00193] signature `sphinx.builders.html.StandaloneHTMLBuilder.init(self)`
- [K00194] signature `sphinx.builders.html.StandaloneHTMLBuilder.create_build_info(self)`
- [K00195] signature `sphinx.builders.html.StandaloneHTMLBuilder._get_translations_js(self)`
- [K00196] signature `sphinx.builders.html.StandaloneHTMLBuilder.get_theme_config(self)`
- [K00197] signature `sphinx.builders.html.StandaloneHTMLBuilder.init_templates(self)`
- [K00198] signature `sphinx.builders.html.StandaloneHTMLBuilder.init_highlighter(self)`
- [K00199] signature `sphinx.builders.html.StandaloneHTMLBuilder.init_css_files(self)`
- [K00200] signature `sphinx.builders.html.StandaloneHTMLBuilder.add_css_file(self, filename: str, **kwargs: str)`
- [K00201] signature `sphinx.builders.html.StandaloneHTMLBuilder.init_js_files(self)`
- [K00202] signature `sphinx.builders.html.StandaloneHTMLBuilder.add_js_file(self, filename: str, **kwargs: str)`

## 4. docs/memory/sphinx/builders/html/__init__.part02.md

router: score=100.857, authority=current-state, freshness=stale-document (covered file changed: sphinx/builders/html/__init__.py)
source: `sphinx/builders/html/__init__.py`

- [K00203] signature `sphinx.builders.html.StandaloneHTMLBuilder.default_translator_class(self)`
- [K00204] signature `sphinx.builders.html.StandaloneHTMLBuilder.math_renderer_name(self)`
- [K00205] signature `sphinx.builders.html.StandaloneHTMLBuilder.get_outdated_docs(self)`
- [K00206] signature `sphinx.builders.html.StandaloneHTMLBuilder.get_asset_paths(self)`
- [K00207] signature `sphinx.builders.html.StandaloneHTMLBuilder.render_partial(self, node: Node)`
- [K00208] signature `sphinx.builders.html.StandaloneHTMLBuilder.prepare_writing(self, docnames: Set[str])`
- [K00209] signature `sphinx.builders.html.StandaloneHTMLBuilder.get_doc_context(self, docname: str, body: str, metatags: str)`
- [K00210] signature `sphinx.builders.html.StandaloneHTMLBuilder.write_doc(self, docname: str, doctree: nodes.document)`
- [K00211] signature `sphinx.builders.html.StandaloneHTMLBuilder.write_doc_serialized(self, docname: str, doctree: nodes.document)`
- [K00212] signature `sphinx.builders.html.StandaloneHTMLBuilder.finish(self)`
- [K00213] signature `sphinx.builders.html.StandaloneHTMLBuilder.gen_indices(self)`
- [K00214] signature `sphinx.builders.html.StandaloneHTMLBuilder.gen_pages_from_extensions(self)`
- [K00215] signature `sphinx.builders.html.StandaloneHTMLBuilder.gen_additional_pages(self)`
- [K00216] signature `sphinx.builders.html.StandaloneHTMLBuilder.write_genindex(self)`
- [K00217] signature `sphinx.builders.html.StandaloneHTMLBuilder.write_domain_indices(self)`

## 5. docs/memory/sphinx/builders/html/__init__.part03.md

router: score=100.857, authority=current-state, freshness=stale-document (covered file changed: sphinx/builders/html/__init__.py)
source: `sphinx/builders/html/__init__.py`

- [K00218] signature `sphinx.builders.html.StandaloneHTMLBuilder.copy_image_files(self)`
- [K00219] signature `sphinx.builders.html.StandaloneHTMLBuilder.copy_download_files(self)`
- [K00220] signature `sphinx.builders.html.StandaloneHTMLBuilder.create_pygments_style_file(self)`
- [K00221] signature `sphinx.builders.html.StandaloneHTMLBuilder.copy_translation_js(self)`
- [K00222] signature `sphinx.builders.html.StandaloneHTMLBuilder.copy_stemmer_js(self)`
- [K00223] signature `sphinx.builders.html.StandaloneHTMLBuilder.copy_theme_static_files(self, context: Dict)`
- [K00224] signature `sphinx.builders.html.StandaloneHTMLBuilder.copy_html_static_files(self, context: Dict)`
- [K00225] signature `sphinx.builders.html.StandaloneHTMLBuilder.copy_html_logo(self)`
- [K00226] signature `sphinx.builders.html.StandaloneHTMLBuilder.copy_html_favicon(self)`
- [K00227] signature `sphinx.builders.html.StandaloneHTMLBuilder.copy_static_files(self)`
- [K00228] signature `sphinx.builders.html.StandaloneHTMLBuilder.copy_extra_files(self)`
- [K00229] signature `sphinx.builders.html.StandaloneHTMLBuilder.write_buildinfo(self)`
- [K00230] signature `sphinx.builders.html.StandaloneHTMLBuilder.cleanup(self)`
- [K00231] signature `sphinx.builders.html.StandaloneHTMLBuilder.post_process_images(self, doctree: Node)`
- [K00232] signature `sphinx.builders.html.StandaloneHTMLBuilder.load_indexer(self, docnames: Iterable[str])`
