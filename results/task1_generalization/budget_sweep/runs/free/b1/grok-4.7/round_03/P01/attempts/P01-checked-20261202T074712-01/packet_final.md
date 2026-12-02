# Stored repository note

Recorded at revision ce16b219a77e. The repository may have changed since.

- [urllib3.retry_method_keyword] `Retry.__init__` no longer takes `method_whitelist`; its current signature is `Retry.__init__(self, total: bool | int | None=10, connect: int | None=None, read: int | None=None, redirect: bool | int | None=None, status: int | None=None, other: int | None=None, allowed_methods: typing.Collection[str] | None=DEFAULT_ALLOWED_METHODS, status_forcelist: typing.Collection[int] | None=None, backoff_factor: float=0, backoff_max: float=DEFAULT_BACKOFF_MAX, raise_on_redirect: bool=True, raise_on_status: bool=True, history: tuple[RequestHistory, ...] | None=None, respect_retry_after_header: bool=True, remove_headers_on_redirect: typing.Collection[str]=DEFAULT_REMOVE_HEADERS_ON_REDIRECT, backoff_jitter: float=0.0)`.  [repaired from the current source]
  source: `src/urllib3/util/retry.py`
