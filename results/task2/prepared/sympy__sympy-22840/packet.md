# Repository memory packet

Recorded at revision 81cd2630631e. The repository may have changed since.

## 1. docs/memory/sympy/matrices/expressions/matexpr.part03.md

router: score=181.032, authority=current-state, freshness=no finding
source: `sympy/matrices/expressions/matexpr.py`

- [K12665] signature `sympy.matrices.expressions.matexpr.MatrixExpr.canonicalize(self)`
- [K12666] signature `sympy.matrices.expressions.matexpr.MatrixExpr.as_coeff_mmul(self)`
- [K12667] signature `sympy.matrices.expressions.matexpr.MatrixExpr.from_index_summation(expr, first_index=None, last_index=None, dimensions=None)`
- [K12668] signature `sympy.matrices.expressions.matexpr.MatrixExpr.applyfunc(self, func)`
- [K12669] signature `sympy.matrices.expressions.matexpr.get_postprocessor(cls)`
- [K12670] signature `sympy.matrices.expressions.matexpr._matrix_derivative(expr, x, old_algorithm=False)`
- [K12671] signature `sympy.matrices.expressions.matexpr._matrix_derivative_old_algorithm(expr, x)`
- [K12672] signature `sympy.matrices.expressions.matexpr.MatrixElement.doit(self, **kwargs)`
- [K12673] signature `sympy.matrices.expressions.matexpr.MatrixElement.indices(self)`
- [K12674] signature `sympy.matrices.expressions.matexpr.MatrixElement._eval_derivative(self, v)`
- [K12675] signature `sympy.matrices.expressions.matexpr.MatrixSymbol.shape(self)`
- [K12676] signature `sympy.matrices.expressions.matexpr.MatrixSymbol.name(self)`
- [K12677] signature `sympy.matrices.expressions.matexpr.MatrixSymbol._entry(self, i, j, **kwargs)`
- [K12678] signature `sympy.matrices.expressions.matexpr.MatrixSymbol.free_symbols(self)`
- [K12679] signature `sympy.matrices.expressions.matexpr.MatrixSymbol._eval_simplify(self, **kwargs)`

## 2. docs/memory/sympy/matrices/expressions/transpose.part01.md

router: score=169.758, authority=current-state, freshness=no finding
source: `sympy/matrices/expressions/transpose.py`

- [K12796] signature `sympy.matrices.expressions.transpose.Transpose.doit(self, **hints)`
- [K12797] signature `sympy.matrices.expressions.transpose.Transpose.arg(self)`
- [K12798] signature `sympy.matrices.expressions.transpose.Transpose.shape(self)`
- [K12799] signature `sympy.matrices.expressions.transpose.Transpose._entry(self, i, j, expand=False, **kwargs)`
- [K12800] signature `sympy.matrices.expressions.transpose.Transpose._eval_adjoint(self)`
- [K12801] signature `sympy.matrices.expressions.transpose.Transpose._eval_conjugate(self)`
- [K12802] signature `sympy.matrices.expressions.transpose.Transpose._eval_transpose(self)`
- [K12803] signature `sympy.matrices.expressions.transpose.Transpose._eval_trace(self)`
- [K12804] signature `sympy.matrices.expressions.transpose.Transpose._eval_determinant(self)`
- [K12805] signature `sympy.matrices.expressions.transpose.Transpose._eval_derivative(self, x)`
- [K12806] signature `sympy.matrices.expressions.transpose.Transpose._eval_derivative_matrix_lines(self, x)`
- [K12807] signature `sympy.matrices.expressions.transpose.transpose(expr)`
- [K12808] signature `sympy.matrices.expressions.transpose.refine_Transpose(expr, assumptions)`

## 3. docs/memory/sympy/matrices/expressions/matexpr.part04.md

router: score=169.728, authority=current-state, freshness=no finding
source: `sympy/matrices/expressions/matexpr.py`

- [K12680] signature `sympy.matrices.expressions.matexpr.MatrixSymbol._eval_derivative(self, x)`
- [K12681] signature `sympy.matrices.expressions.matexpr.MatrixSymbol._eval_derivative_matrix_lines(self, x)`
- [K12682] signature `sympy.matrices.expressions.matexpr.matrix_symbols(expr)`
- [K12683] signature `sympy.matrices.expressions.matexpr._LeftRightArgs.__init__(self, lines, higher=S.One)`
- [K12684] signature `sympy.matrices.expressions.matexpr._LeftRightArgs.transpose(self)`
- [K12685] signature `sympy.matrices.expressions.matexpr._LeftRightArgs._build(expr)`
- [K12686] signature `sympy.matrices.expressions.matexpr._LeftRightArgs.build(self)`
- [K12687] signature `sympy.matrices.expressions.matexpr._LeftRightArgs.matrix_form(self)`
- [K12688] signature `sympy.matrices.expressions.matexpr._LeftRightArgs.rank(self)`
- [K12689] signature `sympy.matrices.expressions.matexpr._LeftRightArgs._multiply_pointer(self, pointer, other)`
- [K12690] signature `sympy.matrices.expressions.matexpr._LeftRightArgs.append_first(self, other)`
- [K12691] signature `sympy.matrices.expressions.matexpr._LeftRightArgs.append_second(self, other)`
- [K12692] signature `sympy.matrices.expressions.matexpr._make_matrix(x)`

## 4. docs/memory/sympy/matrices/expressions/sets.part01.md

router: score=169.232, authority=current-state, freshness=no finding
source: `sympy/matrices/expressions/sets.py`

- [K12740] signature `sympy.matrices.expressions.sets.MatrixSet.shape(self)`
- [K12741] signature `sympy.matrices.expressions.sets.MatrixSet.set(self)`
- [K12742] signature `sympy.matrices.expressions.sets.MatrixSet._contains(self, other)`
- [K12743] signature `sympy.matrices.expressions.sets.MatrixSet._check_dim(cls, dim)`

## 5. docs/memory/sympy/matrices/expressions/hadamard.part01.md

router: score=168.952, authority=current-state, freshness=no finding
source: `sympy/matrices/expressions/hadamard.py`

- [K12573] signature `sympy.matrices.expressions.hadamard.hadamard_product(*matrices)`
- [K12574] signature `sympy.matrices.expressions.hadamard.HadamardProduct.shape(self)`
- [K12575] signature `sympy.matrices.expressions.hadamard.HadamardProduct._entry(self, i, j, **kwargs)`
- [K12576] signature `sympy.matrices.expressions.hadamard.HadamardProduct._eval_transpose(self)`
- [K12577] signature `sympy.matrices.expressions.hadamard.HadamardProduct.doit(self, **ignored)`
- [K12578] signature `sympy.matrices.expressions.hadamard.HadamardProduct._eval_derivative(self, x)`
- [K12579] signature `sympy.matrices.expressions.hadamard.HadamardProduct._eval_derivative_matrix_lines(self, x)`
- [K12580] signature `sympy.matrices.expressions.hadamard.validate(*args)`
- [K12581] signature `sympy.matrices.expressions.hadamard.canonicalize(x)`
- [K12582] signature `sympy.matrices.expressions.hadamard.hadamard_power(base, exp)`
- [K12583] signature `sympy.matrices.expressions.hadamard.HadamardPower.base(self)`
- [K12584] signature `sympy.matrices.expressions.hadamard.HadamardPower.exp(self)`
- [K12585] signature `sympy.matrices.expressions.hadamard.HadamardPower.shape(self)`
- [K12586] signature `sympy.matrices.expressions.hadamard.HadamardPower._entry(self, i, j, **kwargs)`
- [K12587] signature `sympy.matrices.expressions.hadamard.HadamardPower._eval_transpose(self)`
- [K12588] signature `sympy.matrices.expressions.hadamard.HadamardPower._eval_derivative(self, x)`
