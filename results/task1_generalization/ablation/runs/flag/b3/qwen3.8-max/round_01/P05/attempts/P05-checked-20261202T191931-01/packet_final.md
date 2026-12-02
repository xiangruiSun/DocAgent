# Stored repository note

Recorded at revision d16079dd9032. The repository may have changed since.

- [django.make_aware_signature] `make_aware(value, timezone=None, is_dst=...)` in `django/utils/timezone.py` makes a naive datetime aware; `is_dst` chooses between the two occurrences of an ambiguous local time (`is_dst=False` selects the later, standard-time one).  [the source file of this claim has changed since it was recorded; the claim was not checked]
  source: `django/utils/timezone.py`
