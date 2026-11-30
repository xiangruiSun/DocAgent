# Repository memory packet

Recorded at revision e095fab66d32. The repository may have changed since.

## 1. docs/memory/sympy/parsing/sympy_parser.part02.md

router: score=248.31, authority=current-state, freshness=no finding
source: `sympy/parsing/sympy_parser.py`

- [K13255] signature `sympy.parsing.sympy_parser.auto_symbol(tokens, local_dict, global_dict)`
- [K13256] signature `sympy.parsing.sympy_parser.lambda_notation(tokens, local_dict, global_dict)`
- [K13257] signature `sympy.parsing.sympy_parser.factorial_notation(tokens, local_dict, global_dict)`
- [K13258] signature `sympy.parsing.sympy_parser.convert_xor(tokens, local_dict, global_dict)`
- [K13259] signature `sympy.parsing.sympy_parser.repeated_decimals(tokens, local_dict, global_dict)`
- [K13260] signature `sympy.parsing.sympy_parser.auto_number(tokens, local_dict, global_dict)`
- [K13261] signature `sympy.parsing.sympy_parser.rationalize(tokens, local_dict, global_dict)`
- [K13262] signature `sympy.parsing.sympy_parser._transform_equals_sign(tokens, local_dict, global_dict)`
- [K13263] signature `sympy.parsing.sympy_parser.convert_equals_signs(result, local_dict, global_dict)`
- [K13264] signature `sympy.parsing.sympy_parser.stringify_expr(s, local_dict, global_dict, transformations)`
- [K13265] signature `sympy.parsing.sympy_parser.eval_expr(code, local_dict, global_dict)`
- [K13266] signature `sympy.parsing.sympy_parser.parse_expr(s, local_dict=None, transformations=standard_transformations, global_dict=None, evaluate=True)`
- [K13267] signature `sympy.parsing.sympy_parser.evaluateFalse(s)`
- [K13268] signature `sympy.parsing.sympy_parser.EvaluateFalseTransformer.flatten(self, args, func)`

## 2. docs/memory/sympy/core/sympify.part01.md

router: score=221.666, authority=current-state, freshness=no finding
source: `sympy/core/sympify.py`

- [K02013] signature `sympy.core.sympify.SympifyError.__init__(self, expr, base_exc=None)`
- [K02014] signature `sympy.core.sympify._convert_numpy_types(a, **sympify_args)`
- [K02015] signature `sympy.core.sympify.sympify(a, locals=None, convert_xor=True, strict=False, rational=False, evaluate=None)`
- [K02016] signature `sympy.core.sympify._sympify(a)`
- [K02017] signature `sympy.core.sympify.kernS(s)`

## 3. docs/memory/sympy/parsing/sympy_parser.part01.md

router: score=220.141, authority=current-state, freshness=no finding
source: `sympy/parsing/sympy_parser.py`

- [K13240] signature `sympy.parsing.sympy_parser._token_splittable(token)`
- [K13241] signature `sympy.parsing.sympy_parser._token_callable(token, local_dict, global_dict, nextToken=None)`
- [K13242] signature `sympy.parsing.sympy_parser._add_factorial_tokens(name, result)`
- [K13243] signature `sympy.parsing.sympy_parser.AppliedFunction.__init__(self, function, args, exponent=None)`
- [K13244] signature `sympy.parsing.sympy_parser.AppliedFunction.expand(self)`
- [K13245] signature `sympy.parsing.sympy_parser._flatten(result)`
- [K13246] signature `sympy.parsing.sympy_parser._group_parentheses(recursor)`
- [K13247] signature `sympy.parsing.sympy_parser._apply_functions(tokens, local_dict, global_dict)`
- [K13248] signature `sympy.parsing.sympy_parser._implicit_multiplication(tokens, local_dict, global_dict)`
- [K13249] signature `sympy.parsing.sympy_parser._implicit_application(tokens, local_dict, global_dict)`
- [K13250] signature `sympy.parsing.sympy_parser.function_exponentiation(tokens, local_dict, global_dict)`
- [K13251] signature `sympy.parsing.sympy_parser.split_symbols_custom(predicate)`
- [K13252] signature `sympy.parsing.sympy_parser.implicit_multiplication(result, local_dict, global_dict)`
- [K13253] signature `sympy.parsing.sympy_parser.implicit_application(result, local_dict, global_dict)`
- [K13254] signature `sympy.parsing.sympy_parser.implicit_multiplication_application(result, local_dict, global_dict)`

## 4. docs/memory/sympy/parsing/sympy_parser.part03.md

router: score=206.064, authority=current-state, freshness=no finding
source: `sympy/parsing/sympy_parser.py`

- [K13269] signature `sympy.parsing.sympy_parser.EvaluateFalseTransformer.visit_BinOp(self, node)`

## 5. docs/memory/sympy/core/trace.part01.md

router: score=194.918, authority=current-state, freshness=no finding
source: `sympy/core/trace.py`

- [K02018] signature `sympy.core.trace._is_scalar(e)`
- [K02019] signature `sympy.core.trace._cycle_permute(l)`
- [K02020] signature `sympy.core.trace._rearrange_args(l)`
- [K02021] signature `sympy.core.trace.Tr.doit(self, **kwargs)`
- [K02022] signature `sympy.core.trace.Tr.is_number(self)`
- [K02023] signature `sympy.core.trace.Tr.permute(self, pos)`
- [K02024] signature `sympy.core.trace.Tr._hashable_content(self)`
