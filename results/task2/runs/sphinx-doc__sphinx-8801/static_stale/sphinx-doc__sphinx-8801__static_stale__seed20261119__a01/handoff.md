Based on my analysis of the autodoc module, the issue appears to be in how inherited members are processed when dealing with annotation-only attributes. The problem is likely in the ClassDocumenter class which handles class documentation.

Looking at the repository structure and the issue description, when a superclass has an annotation-only member (like `attr1: int  #: docstring`), and a subclass inherits from it, the attribute should be documented even without explicit docstrings in the subclass. 

The key files to examine are:
1. `sphinx/ext/autodoc/__init__.py` - Contains the main Document