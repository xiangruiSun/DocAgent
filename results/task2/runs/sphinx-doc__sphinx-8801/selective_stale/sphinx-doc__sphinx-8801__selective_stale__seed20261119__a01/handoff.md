The issue is in sphinx/ext/autodoc/__init__.py where annotation-only members from superclasses are not properly recognized as documented. The problem occurs in the member processing logic where inherited members without docstrings are treated as undocumented.

Looking at the code structure, I need to identify:
1. How `inherited_members` option is processed
2. How members are determined to be "documented" vs "undocumented"
3. Where annotation-only members from parent classes get filtered out

The key issue is likely in the Documenter class's member processing methods where it checks if a member