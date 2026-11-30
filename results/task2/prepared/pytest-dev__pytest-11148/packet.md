# Repository memory packet

Recorded at revision 24534cdd29d7. The repository may have changed since.

## 1. docs/memory/src/_pytest/logging.part02.md

router: score=124.203, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/logging.py)
source: `src/_pytest/logging.py`

- [K00877] signature `_pytest.logging.LogCaptureHandler.emit(self, record: logging.LogRecord)`
- [K00878] signature `_pytest.logging.LogCaptureHandler.reset(self)`
- [K00879] signature `_pytest.logging.LogCaptureHandler.clear(self)`
- [K00880] signature `_pytest.logging.LogCaptureHandler.handleError(self, record: logging.LogRecord)`
- [K00881] signature `_pytest.logging.LogCaptureFixture.__init__(self, item: nodes.Node, *, _ispytest: bool=False)`
- [K00882] signature `_pytest.logging.LogCaptureFixture._finalize(self)`
- [K00883] signature `_pytest.logging.LogCaptureFixture.handler(self)`
- [K00884] signature `_pytest.logging.LogCaptureFixture.get_records(self, when: "Literal['setup', 'call', 'teardown']")`
- [K00885] signature `_pytest.logging.LogCaptureFixture.text(self)`
- [K00886] signature `_pytest.logging.LogCaptureFixture.records(self)`
- [K00887] signature `_pytest.logging.LogCaptureFixture.record_tuples(self)`
- [K00888] signature `_pytest.logging.LogCaptureFixture.messages(self)`
- [K00889] signature `_pytest.logging.LogCaptureFixture.clear(self)`
- [K00890] signature `_pytest.logging.LogCaptureFixture._force_enable_logging(self, level: Union[int, str], logger_obj: logging.Logger)`
- [K00891] signature `_pytest.logging.LogCaptureFixture.set_level(self, level: Union[int, str], logger: Optional[str]=None)`
- [K00892] signature `_pytest.logging.LogCaptureFixture.at_level(self, level: Union[int, str], logger: Optional[str]=None)`

## 2. docs/memory/src/_pytest/logging.part01.md

router: score=119.147, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/logging.py)
source: `src/_pytest/logging.py`

- [K00863] default `_pytest.logging.DEFAULT_LOG_FORMAT = '%(levelname)-8s %(name)s:%(filename)s:%(lineno)d %(message)s'`
- [K00864] default `_pytest.logging.DEFAULT_LOG_DATE_FORMAT = '%H:%M:%S'`
- [K00865] signature `_pytest.logging._remove_ansi_escape_sequences(text: str)`
- [K00866] signature `_pytest.logging.DatetimeFormatter.formatTime(self, record: LogRecord, datefmt=None)`
- [K00867] signature `_pytest.logging.ColoredLevelFormatter.__init__(self, terminalwriter: TerminalWriter, *args, **kwargs)`
- [K00868] signature `_pytest.logging.ColoredLevelFormatter.add_color_level(self, level: int, *color_opts: str)`
- [K00869] signature `_pytest.logging.ColoredLevelFormatter.format(self, record: logging.LogRecord)`
- [K00870] signature `_pytest.logging.PercentStyleMultiline.__init__(self, fmt: str, auto_indent: Union[int, str, bool, None])`
- [K00871] signature `_pytest.logging.PercentStyleMultiline._get_auto_indent(auto_indent_option: Union[int, str, bool, None])`
- [K00872] signature `_pytest.logging.PercentStyleMultiline.format(self, record: logging.LogRecord)`
- [K00873] signature `_pytest.logging.get_option_ini(config: Config, *names: str)`
- [K00874] signature `_pytest.logging.pytest_addoption(parser: Parser)`
- [K00875] signature `_pytest.logging.catching_logs.__init__(self, handler: _HandlerType, level: Optional[int]=None)`
- [K00876] signature `_pytest.logging.LogCaptureHandler.__init__(self)`

## 3. docs/memory/src/_pytest/logging.part03.md

router: score=117.314, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/logging.py)
source: `src/_pytest/logging.py`

- [K00893] signature `_pytest.logging.caplog(request: FixtureRequest)`
- [K00894] signature `_pytest.logging.get_log_level_for_setting(config: Config, *setting_names: str)`
- [K00895] signature `_pytest.logging.pytest_configure(config: Config)`
- [K00896] signature `_pytest.logging.LoggingPlugin.__init__(self, config: Config)`
- [K00897] signature `_pytest.logging.LoggingPlugin._disable_loggers(self, loggers_to_disable: List[str])`
- [K00898] signature `_pytest.logging.LoggingPlugin._create_formatter(self, log_format, log_date_format, auto_indent)`
- [K00899] signature `_pytest.logging.LoggingPlugin.set_log_path(self, fname: str)`
- [K00900] signature `_pytest.logging.LoggingPlugin._log_cli_enabled(self)`
- [K00901] signature `_pytest.logging.LoggingPlugin.pytest_sessionstart(self)`
- [K00902] signature `_pytest.logging.LoggingPlugin.pytest_collection(self)`
- [K00903] signature `_pytest.logging.LoggingPlugin.pytest_runtestloop(self, session: Session)`
- [K00904] signature `_pytest.logging.LoggingPlugin.pytest_runtest_logstart(self)`
- [K00905] signature `_pytest.logging.LoggingPlugin.pytest_runtest_logreport(self)`
- [K00906] signature `_pytest.logging.LoggingPlugin._runtest_for(self, item: nodes.Item, when: str)`
- [K00907] signature `_pytest.logging.LoggingPlugin.pytest_runtest_setup(self, item: nodes.Item)`
- [K00908] signature `_pytest.logging.LoggingPlugin.pytest_runtest_call(self, item: nodes.Item)`

## 4. docs/memory/src/_pytest/capture.part05.md

router: score=115.761, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/capture.py)
source: `src/_pytest/capture.py`

- [K00401] signature `_pytest.capture.CaptureManager.suspend_global_capture(self, in_: bool=False)`
- [K00402] signature `_pytest.capture.CaptureManager.suspend(self, in_: bool=False)`
- [K00403] signature `_pytest.capture.CaptureManager.resume(self)`
- [K00404] signature `_pytest.capture.CaptureManager.read_global_capture(self)`
- [K00405] signature `_pytest.capture.CaptureManager.set_fixture(self, capture_fixture: 'CaptureFixture[Any]')`
- [K00406] signature `_pytest.capture.CaptureManager.unset_fixture(self)`
- [K00407] signature `_pytest.capture.CaptureManager.activate_fixture(self)`
- [K00408] signature `_pytest.capture.CaptureManager.deactivate_fixture(self)`
- [K00409] signature `_pytest.capture.CaptureManager.suspend_fixture(self)`
- [K00410] signature `_pytest.capture.CaptureManager.resume_fixture(self)`
- [K00411] signature `_pytest.capture.CaptureManager.global_and_fixture_disabled(self)`
- [K00412] signature `_pytest.capture.CaptureManager.item_capture(self, when: str, item: Item)`
- [K00413] signature `_pytest.capture.CaptureManager.pytest_make_collect_report(self, collector: Collector)`
- [K00414] signature `_pytest.capture.CaptureManager.pytest_runtest_setup(self, item: Item)`
- [K00415] signature `_pytest.capture.CaptureManager.pytest_runtest_call(self, item: Item)`
- [K00416] signature `_pytest.capture.CaptureManager.pytest_runtest_teardown(self, item: Item)`
- [K00417] signature `_pytest.capture.CaptureManager.pytest_keyboard_interrupt(self)`

## 5. docs/memory/src/_pytest/capture.part06.md

router: score=112.901, authority=current-state, freshness=stale-document (covered file changed: src/_pytest/capture.py)
source: `src/_pytest/capture.py`

- [K00418] signature `_pytest.capture.CaptureManager.pytest_internalerror(self)`
- [K00419] signature `_pytest.capture.CaptureFixture.__init__(self, captureclass: Type[CaptureBase[AnyStr]], request: SubRequest, *, _ispytest: bool=False)`
- [K00420] signature `_pytest.capture.CaptureFixture._start(self)`
- [K00421] signature `_pytest.capture.CaptureFixture.close(self)`
- [K00422] signature `_pytest.capture.CaptureFixture.readouterr(self)`
- [K00423] signature `_pytest.capture.CaptureFixture._suspend(self)`
- [K00424] signature `_pytest.capture.CaptureFixture._resume(self)`
- [K00425] signature `_pytest.capture.CaptureFixture._is_started(self)`
- [K00426] signature `_pytest.capture.CaptureFixture.disabled(self)`
- [K00427] signature `_pytest.capture.capsys(request: SubRequest)`
- [K00428] signature `_pytest.capture.capsysbinary(request: SubRequest)`
- [K00429] signature `_pytest.capture.capfd(request: SubRequest)`
- [K00430] signature `_pytest.capture.capfdbinary(request: SubRequest)`
