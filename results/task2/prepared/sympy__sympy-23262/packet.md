# Repository memory packet

Recorded at revision 1c20bad333ff. The repository may have changed since.

## 1. docs/memory/sympy/utilities/lambdify.part01.md

router: score=149.473, authority=current-state, freshness=stale-document (covered file changed: sympy/utilities/lambdify.py)
source: `sympy/utilities/lambdify.py`

- [K22853] signature `sympy.utilities.lambdify._import(module, reload=False)`
- [K22854] signature `sympy.utilities.lambdify.lambdify(args: tUnion[Iterable, 'sympy.core.expr.Expr'], expr: 'sympy.core.expr.Expr', modules=None, printer=None, use_imps=True, dummify=False, cse=False)`
- [K22855] signature `sympy.utilities.lambdify._module_present(modname, modlist)`
- [K22856] signature `sympy.utilities.lambdify._get_namespace(m)`
- [K22857] signature `sympy.utilities.lambdify._recursive_to_string(doprint, arg)`
- [K22858] signature `sympy.utilities.lambdify.lambdastr(args, expr, printer=None, dummify=None)`
- [K22859] signature `sympy.utilities.lambdify._EvaluatorPrinter.__init__(self, printer=None, dummify=False)`
- [K22860] signature `sympy.utilities.lambdify._EvaluatorPrinter.doprint(self, funcname, args, expr, *, cses=())`
- [K22861] signature `sympy.utilities.lambdify._EvaluatorPrinter._is_safe_ident(cls, ident)`
- [K22862] signature `sympy.utilities.lambdify._EvaluatorPrinter._preprocess(self, args, expr)`
- [K22863] signature `sympy.utilities.lambdify._EvaluatorPrinter._subexpr(self, expr, dummies_dict)`
- [K22864] signature `sympy.utilities.lambdify._EvaluatorPrinter._print_funcargwrapping(self, args)`
- [K22865] signature `sympy.utilities.lambdify._EvaluatorPrinter._print_unpacking(self, unpackto, arg)`
- [K22866] signature `sympy.utilities.lambdify._TensorflowEvaluatorPrinter._print_unpacking(self, lvalues, rvalue)`

## 2. docs/memory/sympy/utilities/lambdify.part02.md

router: score=145.326, authority=current-state, freshness=stale-document (covered file changed: sympy/utilities/lambdify.py)
source: `sympy/utilities/lambdify.py`

- [K22867] signature `sympy.utilities.lambdify._imp_namespace(expr, namespace=None)`
- [K22868] signature `sympy.utilities.lambdify.implemented_function(symfunc, implementation)`

## 3. docs/memory/sympy/printing/printer.part01.md

router: score=121.814, authority=current-state, freshness=no finding
source: `sympy/printing/printer.py`

- [K19660] signature `sympy.printing.printer.printer_context(printer, **kwargs)`
- [K19661] signature `sympy.printing.printer.Printer._get_initial_settings(cls)`
- [K19662] signature `sympy.printing.printer.Printer.__init__(self, settings=None)`
- [K19663] signature `sympy.printing.printer.Printer.set_global_settings(cls, **settings)`
- [K19664] signature `sympy.printing.printer.Printer.order(self)`
- [K19665] signature `sympy.printing.printer.Printer.doprint(self, expr)`
- [K19666] signature `sympy.printing.printer.Printer._print(self, expr, **kwargs)`
- [K19667] signature `sympy.printing.printer.Printer.emptyPrinter(self, expr)`
- [K19668] signature `sympy.printing.printer.Printer._as_ordered_terms(self, expr, order=None)`
- [K19669] signature `sympy.printing.printer._PrintFunction.__init__(self, f, print_cls: Type[Printer])`
- [K19670] signature `sympy.printing.printer.print_function(print_cls)`

## 4. docs/memory/sympy/tensor/array/expressions/array_expressions.part08.md

router: score=97.287, authority=current-state, freshness=stale-document (covered file changed: sympy/tensor/array/expressions/array_expressions.py)
source: `sympy/tensor/array/expressions/array_expressions.py`

- [K22197] signature `sympy.tensor.array.expressions.array_expressions.ArrayContraction.as_explicit(self)`
- [K22198] signature `sympy.tensor.array.expressions.array_expressions.Reshape.shape(self)`
- [K22199] signature `sympy.tensor.array.expressions.array_expressions.Reshape.expr(self)`
- [K22200] signature `sympy.tensor.array.expressions.array_expressions.Reshape.doit(self, *args, **kwargs)`
- [K22201] signature `sympy.tensor.array.expressions.array_expressions.Reshape.as_explicit(self)`
- [K22202] signature `sympy.tensor.array.expressions.array_expressions._ArgE.__init__(self, element, indices: Optional[List[Optional[int]]]=None)`
- [K22203] signature `sympy.tensor.array.expressions.array_expressions._IndPos.__init__(self, arg: int, rel: int)`
- [K22204] signature `sympy.tensor.array.expressions.array_expressions._EditArrayContraction.__init__(self, base_array: typing.Union[ArrayContraction, ArrayDiagonal, ArrayTensorProduct])`
- [K22205] signature `sympy.tensor.array.expressions.array_expressions._EditArrayContraction.insert_after(self, arg: _ArgE, new_arg: _ArgE)`
- [K22206] signature `sympy.tensor.array.expressions.array_expressions._EditArrayContraction.get_new_contraction_index(self)`
- [K22207] signature `sympy.tensor.array.expressions.array_expressions._EditArrayContraction.refresh_indices(self)`
- [K22208] signature `sympy.tensor.array.expressions.array_expressions._EditArrayContraction.merge_scalars(self)`

## 5. docs/memory/sympy/physics/quantum/spin.part10.md

router: score=96.136, authority=current-state, freshness=no finding
source: `sympy/physics/quantum/spin.py`

- [K14882] signature `sympy.physics.quantum.spin.JzBra.coupled_class(self)`
- [K14883] signature `sympy.physics.quantum.spin._build_coupled(jcoupling, length)`
- [K14884] signature `sympy.physics.quantum.spin.CoupledSpinState._print_label(self, printer, *args)`
- [K14885] signature `sympy.physics.quantum.spin.CoupledSpinState._print_label_pretty(self, printer, *args)`
- [K14886] signature `sympy.physics.quantum.spin.CoupledSpinState._print_label_latex(self, printer, *args)`
- [K14887] signature `sympy.physics.quantum.spin.CoupledSpinState.jn(self)`
- [K14888] signature `sympy.physics.quantum.spin.CoupledSpinState.coupling(self)`
- [K14889] signature `sympy.physics.quantum.spin.CoupledSpinState.coupled_jn(self)`
- [K14890] signature `sympy.physics.quantum.spin.CoupledSpinState.coupled_n(self)`
- [K14891] signature `sympy.physics.quantum.spin.CoupledSpinState._eval_hilbert_space(cls, label)`
- [K14892] signature `sympy.physics.quantum.spin.CoupledSpinState._represent_coupled_base(self, **options)`
- [K14893] signature `sympy.physics.quantum.spin.CoupledSpinState._eval_rewrite_as_Jx(self, *args, **options)`
- [K14894] signature `sympy.physics.quantum.spin.CoupledSpinState._eval_rewrite_as_Jy(self, *args, **options)`
- [K14895] signature `sympy.physics.quantum.spin.CoupledSpinState._eval_rewrite_as_Jz(self, *args, **options)`
- [K14896] signature `sympy.physics.quantum.spin.JxKetCoupled.dual_class(self)`
