# Repository memory packet

Recorded at revision 293dced4d421. The repository may have changed since.

## 1. docs/memory/sphinx/util/matching.part01.md

router: score=146.699, authority=current-state, freshness=no finding
source: `sphinx/util/matching.py`

- [K02750] signature `sphinx.util.matching._translate_pattern(pat: str)`
- [K02751] signature `sphinx.util.matching.compile_matchers(patterns: List[str])`
- [K02752] signature `sphinx.util.matching.Matcher.__init__(self, patterns: List[str])`
- [K02753] signature `sphinx.util.matching.Matcher.match(self, string: str)`
- [K02754] signature `sphinx.util.matching.patmatch(name: str, pat: str)`
- [K02755] signature `sphinx.util.matching.patfilter(names: Iterable[str], pat: str)`

## 2. docs/memory/sphinx/events.part01.md

router: score=145.083, authority=current-state, freshness=stale-document (covered file changed: sphinx/events.py)
source: `sphinx/events.py`

- [K01636] signature `sphinx.events.EventManager.__init__(self, app: 'Sphinx'=None)`
- [K01637] signature `sphinx.events.EventManager.add(self, name: str)`
- [K01638] signature `sphinx.events.EventManager.connect(self, name: str, callback: Callable, priority: int)`
- [K01639] signature `sphinx.events.EventManager.disconnect(self, listener_id: int)`
- [K01640] signature `sphinx.events.EventManager.emit(self, name: str, *args: Any, allowed_exceptions: Tuple['Type[Exception]', ...]=())`
- [K01641] signature `sphinx.events.EventManager.emit_firstresult(self, name: str, *args: Any, allowed_exceptions: Tuple['Type[Exception]', ...]=())`

## 3. docs/memory/sphinx/search/it.part01.md

router: score=135.975, authority=current-state, freshness=stale-document (covered file changed: sphinx/search/it.py)
source: `sphinx/search/it.py`

- [K02328] signature `sphinx.search.it.SearchItalian.init(self, options: Dict)`
- [K02329] signature `sphinx.search.it.SearchItalian.stem(self, word: str)`

## 4. docs/memory/sphinx/domains/rst.part02.md

router: score=134.804, authority=current-state, freshness=stale-document (covered file changed: sphinx/domains/rst.py)
source: `sphinx/domains/rst.py`

- [K01493] signature `sphinx.domains.rst.ReSTDomain.note_object(self, objtype: str, name: str, node_id: str, location: Any=None)`
- [K01494] signature `sphinx.domains.rst.ReSTDomain.clear_doc(self, docname: str)`
- [K01495] signature `sphinx.domains.rst.ReSTDomain.merge_domaindata(self, docnames: List[str], otherdata: Dict)`
- [K01496] signature `sphinx.domains.rst.ReSTDomain.resolve_xref(self, env: BuildEnvironment, fromdocname: str, builder: Builder, typ: str, target: str, node: pending_xref, contnode: Element)`
- [K01497] signature `sphinx.domains.rst.ReSTDomain.resolve_any_xref(self, env: BuildEnvironment, fromdocname: str, builder: Builder, target: str, node: pending_xref, contnode: Element)`
- [K01498] signature `sphinx.domains.rst.ReSTDomain.get_objects(self)`
- [K01499] signature `sphinx.domains.rst.setup(app: Sphinx)`

## 5. docs/memory/sphinx/domains/rst.part01.md

router: score=130.446, authority=current-state, freshness=stale-document (covered file changed: sphinx/domains/rst.py)
source: `sphinx/domains/rst.py`

- [K01478] signature `sphinx.domains.rst.ReSTMarkup.add_target_and_index(self, name: str, sig: str, signode: desc_signature)`
- [K01479] signature `sphinx.domains.rst.ReSTMarkup.get_index_text(self, objectname: str, name: str)`
- [K01480] signature `sphinx.domains.rst.ReSTMarkup.make_old_id(self, name: str)`
- [K01481] signature `sphinx.domains.rst.parse_directive(d: str)`
- [K01482] signature `sphinx.domains.rst.ReSTDirective.handle_signature(self, sig: str, signode: desc_signature)`
- [K01483] signature `sphinx.domains.rst.ReSTDirective.get_index_text(self, objectname: str, name: str)`
- [K01484] signature `sphinx.domains.rst.ReSTDirective.before_content(self)`
- [K01485] signature `sphinx.domains.rst.ReSTDirective.after_content(self)`
- [K01486] signature `sphinx.domains.rst.ReSTDirectiveOption.handle_signature(self, sig: str, signode: desc_signature)`
- [K01487] signature `sphinx.domains.rst.ReSTDirectiveOption.add_target_and_index(self, name: str, sig: str, signode: desc_signature)`
- [K01488] signature `sphinx.domains.rst.ReSTDirectiveOption.current_directive(self)`
- [K01489] signature `sphinx.domains.rst.ReSTDirectiveOption.make_old_id(self, name: str)`
- [K01490] signature `sphinx.domains.rst.ReSTRole.handle_signature(self, sig: str, signode: desc_signature)`
- [K01491] signature `sphinx.domains.rst.ReSTRole.get_index_text(self, objectname: str, name: str)`
- [K01492] signature `sphinx.domains.rst.ReSTDomain.objects(self)`
