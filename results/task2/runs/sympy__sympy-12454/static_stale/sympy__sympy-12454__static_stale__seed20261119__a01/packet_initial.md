# Repository memory packet

Recorded at revision d60497958f6d. The repository may have changed since.

## 1. docs/memory/sympy/matrices/dense.part02.md

router: score=196.087, authority=current-state, freshness=stale-document (covered file changed: sympy/matrices/dense.py)
source: `sympy/matrices/dense.py`

- [K03529] signature `sympy.matrices.dense.DenseMatrix.equals(self, other, failing_expression=False)`
- [K03530] signature `sympy.matrices.dense.DenseMatrix.eye(cls, n)`
- [K03531] signature `sympy.matrices.dense.DenseMatrix.is_Identity(self)`
- [K03532] signature `sympy.matrices.dense.DenseMatrix.reshape(self, rows, cols)`
- [K03533] signature `sympy.matrices.dense.DenseMatrix.row(self, i)`
- [K03534] signature `sympy.matrices.dense.DenseMatrix.tolist(self)`
- [K03535] signature `sympy.matrices.dense.DenseMatrix.zeros(cls, r, c=None)`
- [K03536] signature `sympy.matrices.dense._force_mutable(x)`
- [K03537] signature `sympy.matrices.dense.MutableDenseMatrix._new(cls, *args, **kwargs)`
- [K03538] signature `sympy.matrices.dense.MutableDenseMatrix.as_mutable(self)`
- [K03539] signature `sympy.matrices.dense.MutableDenseMatrix.col_del(self, i)`
- [K03540] signature `sympy.matrices.dense.MutableDenseMatrix.col_op(self, j, f)`
- [K03541] signature `sympy.matrices.dense.MutableDenseMatrix.col_swap(self, i, j)`
- [K03542] signature `sympy.matrices.dense.MutableDenseMatrix.copyin_list(self, key, value)`
- [K03543] signature `sympy.matrices.dense.MutableDenseMatrix.copyin_matrix(self, key, value)`
- [K03544] signature `sympy.matrices.dense.MutableDenseMatrix.fill(self, value)`
- [K03545] signature `sympy.matrices.dense.MutableDenseMatrix.row_del(self, i)`
- [K03546] signature `sympy.matrices.dense.MutableDenseMatrix.row_op(self, i, f)`

## 2. docs/memory/sympy/matrices/dense.part04.md

router: score=183.008, authority=current-state, freshness=stale-document (covered file changed: sympy/matrices/dense.py)
source: `sympy/matrices/dense.py`

- [K03566] signature `sympy.matrices.dense.zeros(r, c=None, cls=None)`

## 3. docs/memory/sympy/matrices/dense.part01.md

router: score=178.651, authority=current-state, freshness=stale-document (covered file changed: sympy/matrices/dense.py)
source: `sympy/matrices/dense.py`

- [K03511] signature `sympy.matrices.dense._iszero(x)`
- [K03512] signature `sympy.matrices.dense.DenseMatrix._cholesky(self)`
- [K03513] signature `sympy.matrices.dense.DenseMatrix._diagonal_solve(self, rhs)`
- [K03514] signature `sympy.matrices.dense.DenseMatrix._eval_adjoint(self)`
- [K03515] signature `sympy.matrices.dense.DenseMatrix._eval_conjugate(self)`
- [K03516] signature `sympy.matrices.dense.DenseMatrix._eval_determinant(self)`
- [K03517] signature `sympy.matrices.dense.DenseMatrix._eval_diff(self, *args, **kwargs)`
- [K03518] signature `sympy.matrices.dense.DenseMatrix._eval_inverse(self, **kwargs)`
- [K03519] signature `sympy.matrices.dense.DenseMatrix._eval_trace(self)`
- [K03520] signature `sympy.matrices.dense.DenseMatrix._eval_transpose(self)`
- [K03521] signature `sympy.matrices.dense.DenseMatrix.as_real_imag(self)`
- [K03522] signature `sympy.matrices.dense.DenseMatrix._LDLdecomposition(self)`
- [K03523] signature `sympy.matrices.dense.DenseMatrix._lower_triangular_solve(self, rhs)`
- [K03524] signature `sympy.matrices.dense.DenseMatrix._upper_triangular_solve(self, rhs)`
- [K03525] signature `sympy.matrices.dense.DenseMatrix.applyfunc(self, f)`
- [K03526] signature `sympy.matrices.dense.DenseMatrix.as_immutable(self)`
- [K03527] signature `sympy.matrices.dense.DenseMatrix.as_mutable(self)`
- [K03528] signature `sympy.matrices.dense.DenseMatrix.col(self, j)`

## 4. docs/memory/sympy/matrices/dense.part03.md

router: score=178.651, authority=current-state, freshness=stale-document (covered file changed: sympy/matrices/dense.py)
source: `sympy/matrices/dense.py`

- [K03547] signature `sympy.matrices.dense.MutableDenseMatrix.row_swap(self, i, j)`
- [K03548] signature `sympy.matrices.dense.MutableDenseMatrix.simplify(self, ratio=1.7, measure=count_ops)`
- [K03549] signature `sympy.matrices.dense.MutableDenseMatrix.zip_row_op(self, i, k, f)`
- [K03550] signature `sympy.matrices.dense.list2numpy(l, dtype=object)`
- [K03551] signature `sympy.matrices.dense.matrix2numpy(m, dtype=object)`
- [K03552] signature `sympy.matrices.dense.rot_axis3(theta)`
- [K03553] signature `sympy.matrices.dense.rot_axis2(theta)`
- [K03554] signature `sympy.matrices.dense.rot_axis1(theta)`
- [K03555] signature `sympy.matrices.dense.symarray(prefix, shape, **kwargs)`
- [K03556] signature `sympy.matrices.dense.casoratian(seqs, n, zero=True)`
- [K03557] signature `sympy.matrices.dense.eye(n, cls=None)`
- [K03558] signature `sympy.matrices.dense.diag(*values, **kwargs)`
- [K03559] signature `sympy.matrices.dense.GramSchmidt(vlist, orthonormal=False)`
- [K03560] signature `sympy.matrices.dense.hessian(f, varlist, constraints=[])`
- [K03561] signature `sympy.matrices.dense.jordan_cell(eigenval, n)`
- [K03562] signature `sympy.matrices.dense.matrix_multiply_elementwise(A, B)`
- [K03563] signature `sympy.matrices.dense.ones(r, c=None)`
- [K03564] signature `sympy.matrices.dense.randMatrix(r, c=None, min=0, max=99, seed=None, symmetric=False, percent=100, prng=None)`
- [K03565] signature `sympy.matrices.dense.wronskian(functions, var, method='bareis')`

## 5. docs/memory/sympy/matrices/matrices.part01.md

router: score=141.842, authority=current-state, freshness=stale-document (covered file changed: sympy/matrices/matrices.py)
source: `sympy/matrices/matrices.py`

- [K03793] signature `sympy.matrices.matrices._iszero(x)`
- [K03794] signature `sympy.matrices.matrices.MatrixRequired._new(cls, *args, **kwargs)`
- [K03795] signature `sympy.matrices.matrices.MatrixShaping._eval_col_insert(self, pos, other)`
- [K03796] signature `sympy.matrices.matrices.MatrixShaping._eval_col_join(self, other)`
- [K03797] signature `sympy.matrices.matrices.MatrixShaping._eval_extract(self, rowsList, colsList)`
- [K03798] signature `sympy.matrices.matrices.MatrixShaping._eval_get_diag_blocks(self)`
- [K03799] signature `sympy.matrices.matrices.MatrixShaping._eval_row_insert(self, pos, other)`
- [K03800] signature `sympy.matrices.matrices.MatrixShaping._eval_row_join(self, other)`
- [K03801] signature `sympy.matrices.matrices.MatrixShaping._eval_tolist(self)`
- [K03802] signature `sympy.matrices.matrices.MatrixShaping._eval_vec(self)`
- [K03803] signature `sympy.matrices.matrices.MatrixShaping.col_insert(self, pos, other)`
- [K03804] signature `sympy.matrices.matrices.MatrixShaping.col_join(self, other)`
- [K03805] signature `sympy.matrices.matrices.MatrixShaping.col(self, j)`
- [K03806] signature `sympy.matrices.matrices.MatrixShaping.extract(self, rowsList, colsList)`
- [K03807] signature `sympy.matrices.matrices.MatrixShaping.get_diag_blocks(self)`
- [K03808] signature `sympy.matrices.matrices.MatrixShaping.reshape(self, rows, cols)`
- [K03809] signature `sympy.matrices.matrices.MatrixShaping.row_insert(self, pos, other)`
