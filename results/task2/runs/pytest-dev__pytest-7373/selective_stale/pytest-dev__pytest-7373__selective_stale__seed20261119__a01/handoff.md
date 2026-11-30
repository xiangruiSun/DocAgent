The issue is in src/_pytest/mark/evaluate.py where the cached_eval function only uses the expression string as cache key, ignoring the globals dictionary that contains item-specific context. This causes incorrect caching when the same expression string is used with different global contexts (like different 'skip' variables in different test modules).

Fix: Remove the caching entirely by:
1. Removing the cached_eval function (lines 21-31)
2. Inlining its logic directly into MarkEvaluator._istrue method (line 101)
3. Replacing `result = cached_eval(self.item.config, expr, d)` with direct evaluat