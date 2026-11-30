# Repository memory packet

Recorded at revision d4f8e4b40ce4. The repository may have changed since.

## 1. docs/memory/src/_pytest/tmpdir.part01.md

router: score=145.916, authority=current-state, freshness=no finding
source: `src/_pytest/tmpdir.py`

- [K01327] signature `_pytest.tmpdir.TempPathFactory.__init__(self, given_basetemp: Optional[Path], trace, basetemp: Optional[Path]=None, *, _ispytest: bool=False)`
- [K01328] signature `_pytest.tmpdir.TempPathFactory.from_config(cls, config: Config, *, _ispytest: bool=False)`
- [K01329] signature `_pytest.tmpdir.TempPathFactory._ensure_relative_to_basetemp(self, basename: str)`
- [K01330] signature `_pytest.tmpdir.TempPathFactory.mktemp(self, basename: str, numbered: bool=True)`
- [K01331] signature `_pytest.tmpdir.TempPathFactory.getbasetemp(self)`
- [K01332] signature `_pytest.tmpdir.TempdirFactory.__init__(self, tmppath_factory: TempPathFactory, *, _ispytest: bool=False)`
- [K01333] signature `_pytest.tmpdir.TempdirFactory.mktemp(self, basename: str, numbered: bool=True)`
- [K01334] signature `_pytest.tmpdir.TempdirFactory.getbasetemp(self)`
- [K01335] signature `_pytest.tmpdir.get_user()`
- [K01336] signature `_pytest.tmpdir.pytest_configure(config: Config)`
- [K01337] signature `_pytest.tmpdir.tmpdir_factory(request: FixtureRequest)`
- [K01338] signature `_pytest.tmpdir.tmp_path_factory(request: FixtureRequest)`
- [K01339] signature `_pytest.tmpdir._mk_tmp(request: FixtureRequest, factory: TempPathFactory)`
- [K01340] signature `_pytest.tmpdir.tmpdir(tmp_path: Path)`
- [K01341] signature `_pytest.tmpdir.tmp_path(request: FixtureRequest, tmp_path_factory: TempPathFactory)`

## 2. docs/memory/src/_pytest/pathlib.part02.md

router: score=128.508, authority=current-state, freshness=no finding
source: `src/_pytest/pathlib.py`

- [K00896] signature `_pytest.pathlib.try_cleanup(path: Path, consider_lock_dead_if_created_before: float)`
- [K00897] signature `_pytest.pathlib.cleanup_candidates(root: Path, prefix: str, keep: int)`
- [K00898] signature `_pytest.pathlib.cleanup_numbered_dir(root: Path, prefix: str, keep: int, consider_lock_dead_if_created_before: float)`
- [K00899] signature `_pytest.pathlib.make_numbered_dir_with_cleanup(root: Path, prefix: str, keep: int, lock_timeout: float)`
- [K00900] signature `_pytest.pathlib.resolve_from_str(input: str, rootpath: Path)`
- [K00901] signature `_pytest.pathlib.fnmatch_ex(pattern: str, path: Union[str, 'os.PathLike[str]'])`
- [K00902] signature `_pytest.pathlib.parts(s: str)`
- [K00903] signature `_pytest.pathlib.symlink_or_skip(src, dst, **kwargs)`
- [K00904] signature `_pytest.pathlib.import_path(p: Union[str, 'os.PathLike[str]'], *, mode: Union[str, ImportMode]=ImportMode.prepend)`
- [K00905] signature `_pytest.pathlib.resolve_package_path(path: Path)`
- [K00906] signature `_pytest.pathlib.visit(path: str, recurse: Callable[['os.DirEntry[str]'], bool])`
- [K00907] signature `_pytest.pathlib.absolutepath(path: Union[Path, str])`
- [K00908] signature `_pytest.pathlib.commonpath(path1: Path, path2: Path)`
- [K00909] signature `_pytest.pathlib.bestrelpath(directory: Path, dest: Path)`

## 3. docs/memory/src/_pytest/pathlib.part01.md

router: score=119.757, authority=current-state, freshness=no finding
source: `src/_pytest/pathlib.py`

- [K00878] default `_pytest.pathlib._IGNORED_WINERRORS = (21, 1921)`
- [K00879] signature `_pytest.pathlib._ignore_error(exception)`
- [K00880] signature `_pytest.pathlib.get_lock_path(path: _AnyPurePath)`
- [K00881] signature `_pytest.pathlib.ensure_reset_dir(path: Path)`
- [K00882] signature `_pytest.pathlib.on_rm_rf_error(func, path: str, exc, *, start_path: Path)`
- [K00883] signature `_pytest.pathlib.ensure_extended_length_path(path: Path)`
- [K00884] signature `_pytest.pathlib.get_extended_length_path_str(path: str)`
- [K00885] signature `_pytest.pathlib.rm_rf(path: Path)`
- [K00886] signature `_pytest.pathlib.find_prefixed(root: Path, prefix: str)`
- [K00887] signature `_pytest.pathlib.extract_suffixes(iter: Iterable[PurePath], prefix: str)`
- [K00888] signature `_pytest.pathlib.find_suffixes(root: Path, prefix: str)`
- [K00889] signature `_pytest.pathlib.parse_num(maybe_num)`
- [K00890] signature `_pytest.pathlib._force_symlink(root: Path, target: Union[str, PurePath], link_to: Union[str, Path])`
- [K00891] signature `_pytest.pathlib.make_numbered_dir(root: Path, prefix: str)`
- [K00892] signature `_pytest.pathlib.create_cleanup_lock(p: Path)`
- [K00893] signature `_pytest.pathlib.register_cleanup_lock_removal(lock_path: Path, register=atexit.register)`
- [K00894] signature `_pytest.pathlib.maybe_delete_a_numbered_dir(path: Path)`
- [K00895] signature `_pytest.pathlib.ensure_deletable(path: Path, consider_lock_dead_if_created_before: float)`

## 4. docs/memory/src/pytest/collect.part01.md

router: score=115.837, authority=current-state, freshness=no finding
source: `src/pytest/collect.py`

- [K01379] signature `pytest.collect.FakeCollectModule.__init__(self)`

## 5. docs/memory/src/_pytest/python.part02.md

router: score=97.942, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/python.py)
source: `src/_pytest/python.py`

- [K01069] signature `_pytest.python.PyCollector.classnamefilter(self, name: str)`
- [K01070] signature `_pytest.python.PyCollector.istestfunction(self, obj: object, name: str)`
- [K01071] signature `_pytest.python.PyCollector.istestclass(self, obj: object, name: str)`
- [K01072] signature `_pytest.python.PyCollector._matches_prefix_or_glob_option(self, option_name: str, name: str)`
- [K01073] signature `_pytest.python.PyCollector.collect(self)`
- [K01074] signature `_pytest.python.PyCollector._genfunctions(self, name: str, funcobj)`
- [K01075] signature `_pytest.python.Module._getobj(self)`
- [K01076] signature `_pytest.python.Module.collect(self)`
- [K01077] signature `_pytest.python.Module._inject_setup_module_fixture(self)`
- [K01078] signature `_pytest.python.Module._inject_setup_function_fixture(self)`
- [K01079] signature `_pytest.python.Module._importtestmodule(self)`
- [K01080] signature `_pytest.python.Package.__init__(self, fspath: py.path.local, parent: nodes.Collector, config=None, session=None, nodeid=None)`
- [K01081] signature `_pytest.python.Package.setup(self)`
- [K01082] signature `_pytest.python.Package.gethookproxy(self, fspath: 'os.PathLike[str]')`
- [K01083] signature `_pytest.python.Package.isinitpath(self, path: Union[str, 'os.PathLike[str]'])`
- [K01084] signature `_pytest.python.Package._recurse(self, direntry: 'os.DirEntry[str]')`
- [K01085] signature `_pytest.python.Package._collectfile(self, fspath: Path, handle_dupes: bool=True)`
