# Repository memory packet

Recorded at revision 8dcb72f6abe5. The repository may have changed since.

## 1. docs/memory/sympy/concrete/guess.part01.md

router: score=140.123, authority=current-state, freshness=no finding
source: `sympy/concrete/guess.py`

- [K01082] signature `sympy.concrete.guess.find_simple_recurrence_vector(l)`
- [K01083] signature `sympy.concrete.guess.find_simple_recurrence(v, A=Function('a'), N=Symbol('n'))`
- [K01084] signature `sympy.concrete.guess.rationalize(x, maxcoeff=10000)`
- [K01085] signature `sympy.concrete.guess.guess_generating_function_rational(v, X=Symbol('x'))`
- [K01086] signature `sympy.concrete.guess.guess_generating_function(v, X=Symbol('x'), types=['all'], maxsqrtn=2)`
- [K01087] signature `sympy.concrete.guess.guess(l, all=False, evaluate=True, niter=2, variables=None)`

## 2. docs/memory/sympy/functions/elementary/piecewise.part01.md

router: score=129.137, authority=current-state, freshness=stale-document (covered file changed: sympy/functions/elementary/piecewise.py)
source: `sympy/functions/elementary/piecewise.py`

- [K02440] signature `sympy.functions.elementary.piecewise.ExprCondPair.expr(self)`
- [K02441] signature `sympy.functions.elementary.piecewise.ExprCondPair.cond(self)`
- [K02442] signature `sympy.functions.elementary.piecewise.ExprCondPair.is_commutative(self)`
- [K02443] signature `sympy.functions.elementary.piecewise.ExprCondPair._eval_simplify(self, ratio, measure, rational, inverse)`
- [K02444] signature `sympy.functions.elementary.piecewise.Piecewise.eval(cls, *_args)`
- [K02445] signature `sympy.functions.elementary.piecewise.Piecewise.doit(self, **hints)`
- [K02446] signature `sympy.functions.elementary.piecewise.Piecewise._eval_simplify(self, ratio, measure, rational, inverse)`
- [K02447] signature `sympy.functions.elementary.piecewise.Piecewise._eval_as_leading_term(self, x)`
- [K02448] signature `sympy.functions.elementary.piecewise.Piecewise._eval_adjoint(self)`
- [K02449] signature `sympy.functions.elementary.piecewise.Piecewise._eval_conjugate(self)`
- [K02450] signature `sympy.functions.elementary.piecewise.Piecewise._eval_derivative(self, x)`
- [K02451] signature `sympy.functions.elementary.piecewise.Piecewise._eval_evalf(self, prec)`
- [K02452] signature `sympy.functions.elementary.piecewise.Piecewise.piecewise_integrate(self, x, **kwargs)`
- [K02453] signature `sympy.functions.elementary.piecewise.Piecewise._handle_irel(self, x, handler)`
- [K02454] signature `sympy.functions.elementary.piecewise.Piecewise._eval_integral(self, x, _first=True, **kwargs)`

## 3. docs/memory/sympy/functions/elementary/piecewise.part02.md

router: score=129.137, authority=current-state, freshness=stale-document (covered file changed: sympy/functions/elementary/piecewise.py)
source: `sympy/functions/elementary/piecewise.py`

- [K02455] signature `sympy.functions.elementary.piecewise.Piecewise._eval_interval(self, sym, a, b, _first=True)`
- [K02456] signature `sympy.functions.elementary.piecewise.Piecewise._intervals(self, sym)`
- [K02457] signature `sympy.functions.elementary.piecewise.Piecewise._eval_nseries(self, x, n, logx)`
- [K02458] signature `sympy.functions.elementary.piecewise.Piecewise._eval_power(self, s)`
- [K02459] signature `sympy.functions.elementary.piecewise.Piecewise._eval_subs(self, old, new)`
- [K02460] signature `sympy.functions.elementary.piecewise.Piecewise._eval_transpose(self)`
- [K02461] signature `sympy.functions.elementary.piecewise.Piecewise._eval_template_is_attr(self, is_attr)`
- [K02462] signature `sympy.functions.elementary.piecewise.Piecewise.as_expr_set_pairs(self, domain=S.Reals)`
- [K02463] signature `sympy.functions.elementary.piecewise.Piecewise._eval_rewrite_as_ITE(self, *args, **kwargs)`
- [K02464] signature `sympy.functions.elementary.piecewise.piecewise_fold(expr)`
- [K02465] signature `sympy.functions.elementary.piecewise._clip(A, B, k)`

## 4. docs/memory/sympy/simplify/cse_main.part01.md

router: score=77.277, authority=current-state, freshness=no finding
source: `sympy/simplify/cse_main.py`

- [K11478] signature `sympy.simplify.cse_main.reps_toposort(r)`
- [K11479] signature `sympy.simplify.cse_main.cse_separate(r, e)`
- [K11480] signature `sympy.simplify.cse_main.preprocess_for_cse(expr, optimizations)`
- [K11481] signature `sympy.simplify.cse_main.postprocess_for_cse(expr, optimizations)`
- [K11482] signature `sympy.simplify.cse_main.FuncArgTracker.__init__(self, funcs)`
- [K11483] signature `sympy.simplify.cse_main.FuncArgTracker.get_args_in_value_order(self, argset)`
- [K11484] signature `sympy.simplify.cse_main.FuncArgTracker.get_or_add_value_number(self, value)`
- [K11485] signature `sympy.simplify.cse_main.FuncArgTracker.stop_arg_tracking(self, func_i)`
- [K11486] signature `sympy.simplify.cse_main.FuncArgTracker.get_common_arg_candidates(self, argset, min_func_i=0)`
- [K11487] signature `sympy.simplify.cse_main.FuncArgTracker.get_subset_candidates(self, argset, restrict_to_funcset=None)`
- [K11488] signature `sympy.simplify.cse_main.FuncArgTracker.update_func_argset(self, func_i, new_argset)`
- [K11489] signature `sympy.simplify.cse_main.Unevaluated.__init__(self, func, args)`
- [K11490] signature `sympy.simplify.cse_main.Unevaluated.as_unevaluated_basic(self)`
- [K11491] signature `sympy.simplify.cse_main.Unevaluated.free_symbols(self)`
- [K11492] signature `sympy.simplify.cse_main.match_common_args(func_class, funcs, opt_subs)`
- [K11493] signature `sympy.simplify.cse_main.opt_cse(exprs, order='canonical')`

## 5. docs/memory/sympy/sets/sets.part04.md

router: score=76.584, authority=current-state, freshness=stale-document (covered file changed: sympy/sets/sets.py)
source: `sympy/sets/sets.py`

- [K11425] signature `sympy.sets.sets.Union._eval_evalf(self, prec)`
- [K11426] signature `sympy.sets.sets.Intersection.identity(self)`
- [K11427] signature `sympy.sets.sets.Intersection.zero(self)`
- [K11428] signature `sympy.sets.sets.Intersection.args(self)`
- [K11429] signature `sympy.sets.sets.Intersection.is_iterable(self)`
- [K11430] signature `sympy.sets.sets.Intersection._inf(self)`
- [K11431] signature `sympy.sets.sets.Intersection._sup(self)`
- [K11432] signature `sympy.sets.sets.Intersection._contains(self, other)`
- [K11433] signature `sympy.sets.sets.Intersection._handle_finite_sets(args)`
- [K11434] signature `sympy.sets.sets.Intersection.as_relational(self, symbol)`
- [K11435] signature `sympy.sets.sets.Complement.reduce(A, B)`
- [K11436] signature `sympy.sets.sets.Complement._contains(self, other)`
- [K11437] signature `sympy.sets.sets.EmptySet._measure(self)`
- [K11438] signature `sympy.sets.sets.EmptySet._contains(self, other)`
- [K11439] signature `sympy.sets.sets.EmptySet.as_relational(self, symbol)`
- [K11440] signature `sympy.sets.sets.EmptySet._eval_powerset(self)`
- [K11441] signature `sympy.sets.sets.EmptySet._boundary(self)`
- [K11442] signature `sympy.sets.sets.EmptySet._complement(self, other)`
- [K11443] signature `sympy.sets.sets.EmptySet._symmetric_difference(self, other)`
- [K11444] signature `sympy.sets.sets.UniversalSet._complement(self, other)`
- [K11445] signature `sympy.sets.sets.UniversalSet._symmetric_difference(self, other)`
