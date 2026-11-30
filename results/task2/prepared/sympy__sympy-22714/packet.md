# Repository memory packet

Recorded at revision b2b13055cf15. The repository may have changed since.

## 1. docs/memory/sympy/parsing/sympy_parser.part02.md

router: score=244.545, authority=current-state, freshness=stale-document (covered file changed: sympy/parsing/sympy_parser.py)
source: `sympy/parsing/sympy_parser.py`

- [K13523] signature `sympy.parsing.sympy_parser.auto_symbol(tokens, local_dict, global_dict)`
- [K13524] signature `sympy.parsing.sympy_parser.lambda_notation(tokens, local_dict, global_dict)`
- [K13525] signature `sympy.parsing.sympy_parser.factorial_notation(tokens, local_dict, global_dict)`
- [K13526] signature `sympy.parsing.sympy_parser.convert_xor(tokens, local_dict, global_dict)`
- [K13527] signature `sympy.parsing.sympy_parser.repeated_decimals(tokens, local_dict, global_dict)`
- [K13528] signature `sympy.parsing.sympy_parser.auto_number(tokens, local_dict, global_dict)`
- [K13529] signature `sympy.parsing.sympy_parser.rationalize(tokens, local_dict, global_dict)`
- [K13530] signature `sympy.parsing.sympy_parser._transform_equals_sign(tokens, local_dict, global_dict)`
- [K13531] signature `sympy.parsing.sympy_parser.convert_equals_signs(result, local_dict, global_dict)`
- [K13532] signature `sympy.parsing.sympy_parser.stringify_expr(s, local_dict, global_dict, transformations)`
- [K13533] signature `sympy.parsing.sympy_parser.eval_expr(code, local_dict, global_dict)`
- [K13534] signature `sympy.parsing.sympy_parser.parse_expr(s, local_dict=None, transformations=standard_transformations, global_dict=None, evaluate=True)`
- [K13535] signature `sympy.parsing.sympy_parser.evaluateFalse(s)`
- [K13536] signature `sympy.parsing.sympy_parser.EvaluateFalseTransformer.flatten(self, args, func)`

## 2. docs/memory/sympy/core/sympify.part01.md

router: score=217.019, authority=current-state, freshness=no finding
source: `sympy/core/sympify.py`

- [K01900] signature `sympy.core.sympify.SympifyError.__init__(self, expr, base_exc=None)`
- [K01901] signature `sympy.core.sympify._is_numpy_instance(a)`
- [K01902] signature `sympy.core.sympify._convert_numpy_types(a, **sympify_args)`
- [K01903] signature `sympy.core.sympify.sympify(a, locals=None, convert_xor=True, strict=False, rational=False, evaluate=None)`
- [K01904] signature `sympy.core.sympify._sympify(a)`
- [K01905] signature `sympy.core.sympify.kernS(s)`

## 3. docs/memory/sympy/parsing/sympy_parser.part01.md

router: score=216.433, authority=current-state, freshness=stale-document (covered file changed: sympy/parsing/sympy_parser.py)
source: `sympy/parsing/sympy_parser.py`

- [K13508] signature `sympy.parsing.sympy_parser._token_splittable(token)`
- [K13509] signature `sympy.parsing.sympy_parser._token_callable(token, local_dict, global_dict, nextToken=None)`
- [K13510] signature `sympy.parsing.sympy_parser._add_factorial_tokens(name, result)`
- [K13511] signature `sympy.parsing.sympy_parser.AppliedFunction.__init__(self, function, args, exponent=None)`
- [K13512] signature `sympy.parsing.sympy_parser.AppliedFunction.expand(self)`
- [K13513] signature `sympy.parsing.sympy_parser._flatten(result)`
- [K13514] signature `sympy.parsing.sympy_parser._group_parentheses(recursor)`
- [K13515] signature `sympy.parsing.sympy_parser._apply_functions(tokens, local_dict, global_dict)`
- [K13516] signature `sympy.parsing.sympy_parser._implicit_multiplication(tokens, local_dict, global_dict)`
- [K13517] signature `sympy.parsing.sympy_parser._implicit_application(tokens, local_dict, global_dict)`
- [K13518] signature `sympy.parsing.sympy_parser.function_exponentiation(tokens, local_dict, global_dict)`
- [K13519] signature `sympy.parsing.sympy_parser.split_symbols_custom(predicate)`
- [K13520] signature `sympy.parsing.sympy_parser.implicit_multiplication(result, local_dict, global_dict)`
- [K13521] signature `sympy.parsing.sympy_parser.implicit_application(result, local_dict, global_dict)`
- [K13522] signature `sympy.parsing.sympy_parser.implicit_multiplication_application(result, local_dict, global_dict)`

## 4. docs/memory/sympy/geometry/point.part02.md

router: score=201.824, authority=current-state, freshness=no finding
source: `sympy/geometry/point.py`

- [K03630] signature `sympy.geometry.point.Point.canberra_distance(self, p)`
- [K03631] signature `sympy.geometry.point.Point.unit(self)`
- [K03632] signature `sympy.geometry.point.Point2D.bounds(self)`
- [K03633] signature `sympy.geometry.point.Point2D.rotate(self, angle, pt=None)`
- [K03634] signature `sympy.geometry.point.Point2D.scale(self, x=1, y=1, pt=None)`
- [K03635] signature `sympy.geometry.point.Point2D.transform(self, matrix)`
- [K03636] signature `sympy.geometry.point.Point2D.translate(self, x=0, y=0)`
- [K03637] signature `sympy.geometry.point.Point2D.coordinates(self)`
- [K03638] signature `sympy.geometry.point.Point2D.x(self)`
- [K03639] signature `sympy.geometry.point.Point2D.y(self)`
- [K03640] signature `sympy.geometry.point.Point3D.are_collinear(*points)`
- [K03641] signature `sympy.geometry.point.Point3D.direction_cosine(self, point)`
- [K03642] signature `sympy.geometry.point.Point3D.direction_ratio(self, point)`
- [K03643] signature `sympy.geometry.point.Point3D.intersection(self, other)`
- [K03644] signature `sympy.geometry.point.Point3D.scale(self, x=1, y=1, z=1, pt=None)`
- [K03645] signature `sympy.geometry.point.Point3D.transform(self, matrix)`
- [K03646] signature `sympy.geometry.point.Point3D.translate(self, x=0, y=0, z=0)`
- [K03647] signature `sympy.geometry.point.Point3D.coordinates(self)`
- [K03648] signature `sympy.geometry.point.Point3D.x(self)`
- [K03649] signature `sympy.geometry.point.Point3D.y(self)`

## 5. docs/memory/sympy/parsing/sympy_parser.part03.md

router: score=199.356, authority=current-state, freshness=stale-document (covered file changed: sympy/parsing/sympy_parser.py)
source: `sympy/parsing/sympy_parser.py`

- [K13537] signature `sympy.parsing.sympy_parser.EvaluateFalseTransformer.visit_BinOp(self, node)`
- [K13538] signature `sympy.parsing.sympy_parser.EvaluateFalseTransformer.visit_Call(self, node)`
- [K13539] signature `sympy.parsing.sympy_parser._T.__init__(self)`
