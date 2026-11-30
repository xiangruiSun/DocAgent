# Repository memory packet

Recorded at revision b54943842363. The repository may have changed since.

## 1. docs/memory/src/_pytest/_code/source.part01.md

router: score=99.33, authority=current-state, freshness=no finding
source: `src/_pytest/_code/source.py`

- [K00078] signature `_pytest._code.source.Source.__init__(self, *parts, **kwargs)`
- [K00079] signature `_pytest._code.source.Source.strip(self)`
- [K00080] signature `_pytest._code.source.Source.putaround(self, before='', after='', indent=' ' * 4)`
- [K00081] signature `_pytest._code.source.Source.indent(self, indent=' ' * 4)`
- [K00082] signature `_pytest._code.source.Source.getstatement(self, lineno)`
- [K00083] signature `_pytest._code.source.Source.getstatementrange(self, lineno)`
- [K00084] signature `_pytest._code.source.Source.deindent(self)`
- [K00085] signature `_pytest._code.source.Source.isparseable(self, deindent=True)`
- [K00086] signature `_pytest._code.source.Source.compile(self, filename=None, mode='exec', flag=0, dont_inherit=0, _genframe=None)`
- [K00087] signature `_pytest._code.source.compile_(source, filename=None, mode='exec', flags=0, dont_inherit=0)`
- [K00088] signature `_pytest._code.source.getfslineno(obj)`
- [K00089] signature `_pytest._code.source.findsource(obj)`
- [K00090] signature `_pytest._code.source.getsource(obj, **kwargs)`
- [K00091] signature `_pytest._code.source.deindent(lines)`
- [K00092] signature `_pytest._code.source.get_statement_startend2(lineno, node)`
- [K00093] signature `_pytest._code.source.getstatementrange_ast(lineno, source, assertion=False, astnode=None)`

## 2. docs/memory/src/_pytest/deprecated.part01.md

router: score=72.112, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/deprecated.py)
source: `src/_pytest/deprecated.py`

- [K00407] default `_pytest.deprecated.YIELD_TESTS = 'yield tests were removed in pytest 4.0 - {name} will be ignored'`
- [K00408] default `_pytest.deprecated.CFG_PYTEST_SECTION = '[pytest] section in {filename} files is no longer supported, change to [tool:pytest] instead.'`

## 3. docs/memory/src/_pytest/assertion/rewrite.part02.md

router: score=71.552, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/assertion/rewrite.py)
source: `src/_pytest/assertion/rewrite.py`

- [K00122] default `_pytest.assertion.rewrite.BOM_UTF8 = 'ï»¿'`
- [K00123] signature `_pytest.assertion.rewrite._rewrite_test(config, fn)`
- [K00124] signature `_pytest.assertion.rewrite._read_pyc(source, pyc, trace=lambda x: None)`
- [K00125] signature `_pytest.assertion.rewrite.rewrite_asserts(mod, module_path=None, config=None)`
- [K00126] signature `_pytest.assertion.rewrite._saferepr(obj)`
- [K00127] signature `_pytest.assertion.rewrite._format_assertmsg(obj)`
- [K00128] signature `_pytest.assertion.rewrite._should_repr_global_name(obj)`
- [K00129] signature `_pytest.assertion.rewrite._format_boolop(explanations, is_or)`
- [K00130] signature `_pytest.assertion.rewrite._call_reprcompare(ops, results, expls, each_obj)`
- [K00131] signature `_pytest.assertion.rewrite.set_location(node, lineno, col_offset)`
- [K00132] signature `_pytest.assertion.rewrite.AssertionRewriter.__init__(self, module_path, config)`
- [K00133] signature `_pytest.assertion.rewrite.AssertionRewriter.run(self, mod)`
- [K00134] signature `_pytest.assertion.rewrite.AssertionRewriter.is_rewrite_disabled(docstring)`
- [K00135] signature `_pytest.assertion.rewrite.AssertionRewriter.variable(self)`
- [K00136] signature `_pytest.assertion.rewrite.AssertionRewriter.assign(self, expr)`
- [K00137] signature `_pytest.assertion.rewrite.AssertionRewriter.display(self, expr)`
- [K00138] signature `_pytest.assertion.rewrite.AssertionRewriter.helper(self, name, *args)`

## 4. docs/memory/src/_pytest/fixtures.part04.md

router: score=71.552, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/fixtures.py)
source: `src/_pytest/fixtures.py`

- [K00498] signature `_pytest.fixtures.FixtureDef.finish(self, request)`
- [K00499] signature `_pytest.fixtures.FixtureDef.execute(self, request)`
- [K00500] signature `_pytest.fixtures.resolve_fixture_function(fixturedef, request)`
- [K00501] signature `_pytest.fixtures.pytest_fixture_setup(fixturedef, request)`
- [K00502] signature `_pytest.fixtures._ensure_immutable_ids(ids)`
- [K00503] signature `_pytest.fixtures.wrap_function_to_error_out_if_called_directly(function, fixture_marker)`
- [K00504] signature `_pytest.fixtures.fixture(scope='function', params=None, autouse=False, ids=None, name=None)`
- [K00505] signature `_pytest.fixtures.yield_fixture(scope='function', params=None, autouse=False, ids=None, name=None)`
- [K00506] signature `_pytest.fixtures.pytestconfig(request)`
- [K00507] signature `_pytest.fixtures.FixtureManager.__init__(self, session)`
- [K00508] signature `_pytest.fixtures.FixtureManager.getfixtureinfo(self, node, func, cls, funcargs=True)`
- [K00509] signature `_pytest.fixtures.FixtureManager.pytest_plugin_registered(self, plugin)`
- [K00510] signature `_pytest.fixtures.FixtureManager._getautousenames(self, nodeid)`
- [K00511] signature `_pytest.fixtures.FixtureManager.getfixtureclosure(self, fixturenames, parentnode)`
- [K00512] signature `_pytest.fixtures.FixtureManager.pytest_generate_tests(self, metafunc)`
- [K00513] signature `_pytest.fixtures.FixtureManager.pytest_collection_modifyitems(self, items)`

## 5. docs/memory/src/_pytest/fixtures.part03.md

router: score=70.859, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/fixtures.py)
source: `src/_pytest/fixtures.py`

- [K00482] signature `_pytest.fixtures.FixtureRequest._factorytraceback(self)`
- [K00483] signature `_pytest.fixtures.FixtureRequest._getscopeitem(self, scope)`
- [K00484] signature `_pytest.fixtures.SubRequest.__init__(self, request, scope, param, param_index, fixturedef)`
- [K00485] signature `_pytest.fixtures.SubRequest.addfinalizer(self, finalizer)`
- [K00486] signature `_pytest.fixtures.SubRequest._schedule_finalizers(self, fixturedef, subrequest)`
- [K00487] signature `_pytest.fixtures.scopemismatch(currentscope, newscope)`
- [K00488] signature `_pytest.fixtures.scope2index(scope, descr, where=None)`
- [K00489] signature `_pytest.fixtures.FixtureLookupError.__init__(self, argname, request, msg=None)`
- [K00490] signature `_pytest.fixtures.FixtureLookupError.formatrepr(self)`
- [K00491] signature `_pytest.fixtures.FixtureLookupErrorRepr.__init__(self, filename, firstlineno, tblines, errorstring, argname)`
- [K00492] signature `_pytest.fixtures.FixtureLookupErrorRepr.toterminal(self, tw)`
- [K00493] signature `_pytest.fixtures.fail_fixturefunc(fixturefunc, msg)`
- [K00494] signature `_pytest.fixtures.call_fixture_func(fixturefunc, request, kwargs)`
- [K00495] signature `_pytest.fixtures._teardown_yield_fixture(fixturefunc, it)`
- [K00496] signature `_pytest.fixtures.FixtureDef.__init__(self, fixturemanager, baseid, argname, func, scope, params, unittest=False, ids=None)`
- [K00497] signature `_pytest.fixtures.FixtureDef.addfinalizer(self, finalizer)`
