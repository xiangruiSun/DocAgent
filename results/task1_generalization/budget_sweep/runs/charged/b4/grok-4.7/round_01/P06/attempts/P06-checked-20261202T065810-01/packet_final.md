# Stored repository note

Recorded at revision 8208381ba6a3. The repository may have changed since.

- [django.log_response_signature] `log_response` no longer takes `exc_info`; its current signature is `log_response(message, *args, response=None, request=None, logger=request_logger, level=None, exception=None)`.  [repaired from the current source]
  source: `django/utils/log.py`
