# Repository memory packet

Recorded at revision c4620e5c336e. The repository may have changed since.

## 1. docs/memory/sympy/core/numbers.part02.md

router: score=185.039, authority=current-state, freshness=stale-document (covered file changed: sympy/core/numbers.py)
source: `sympy/core/numbers.py`

- [K01430] signature `sympy.core.numbers.Number.class_key(cls)`
- [K01431] signature `sympy.core.numbers.Number.sort_key(self, order=None)`
- [K01432] signature `sympy.core.numbers.Number.is_constant(self, *wrt, **flags)`
- [K01433] signature `sympy.core.numbers.Number.as_coeff_mul(self, *deps, **kwargs)`
- [K01434] signature `sympy.core.numbers.Number.as_coeff_add(self, *deps)`
- [K01435] signature `sympy.core.numbers.Number.as_coeff_Mul(self, rational=False)`
- [K01436] signature `sympy.core.numbers.Number.as_coeff_Add(self, rational=False)`
- [K01437] signature `sympy.core.numbers.Number.gcd(self, other)`
- [K01438] signature `sympy.core.numbers.Number.lcm(self, other)`
- [K01439] signature `sympy.core.numbers.Number.cofactors(self, other)`
- [K01440] signature `sympy.core.numbers.Float._new(cls, _mpf_, _prec)`
- [K01441] signature `sympy.core.numbers.Float._hashable_content(self)`
- [K01442] signature `sympy.core.numbers.Float.floor(self)`
- [K01443] signature `sympy.core.numbers.Float.ceiling(self)`
- [K01444] signature `sympy.core.numbers.Float.num(self)`
- [K01445] signature `sympy.core.numbers.Float._as_mpf_val(self, prec)`
- [K01446] signature `sympy.core.numbers.Float._as_mpf_op(self, prec)`
- [K01447] signature `sympy.core.numbers.Float._eval_is_finite(self)`
- [K01448] signature `sympy.core.numbers.Float._eval_is_infinite(self)`
- [K01449] signature `sympy.core.numbers.Float._eval_is_integer(self)`

## 2. docs/memory/sympy/core/numbers.part03.md

router: score=179.544, authority=current-state, freshness=stale-document (covered file changed: sympy/core/numbers.py)
source: `sympy/core/numbers.py`

- [K01450] signature `sympy.core.numbers.Float._eval_is_negative(self)`
- [K01451] signature `sympy.core.numbers.Float._eval_is_positive(self)`
- [K01452] signature `sympy.core.numbers.Float._eval_is_zero(self)`
- [K01453] signature `sympy.core.numbers.Float._eval_power(self, expt)`
- [K01454] signature `sympy.core.numbers.Float.epsilon_eq(self, other, epsilon='1e-15')`
- [K01455] signature `sympy.core.numbers.Float._sage_(self)`
- [K01456] signature `sympy.core.numbers.Rational.limit_denominator(self, max_denominator=1000000)`
- [K01457] signature `sympy.core.numbers.Rational._hashable_content(self)`
- [K01458] signature `sympy.core.numbers.Rational._eval_is_positive(self)`
- [K01459] signature `sympy.core.numbers.Rational._eval_is_zero(self)`
- [K01460] signature `sympy.core.numbers.Rational._eval_power(self, expt)`
- [K01461] signature `sympy.core.numbers.Rational._as_mpf_val(self, prec)`
- [K01462] signature `sympy.core.numbers.Rational._mpmath_(self, prec, rnd)`
- [K01463] signature `sympy.core.numbers.Rational.floor(self)`
- [K01464] signature `sympy.core.numbers.Rational.ceiling(self)`
- [K01465] signature `sympy.core.numbers.Rational.factors(self, limit=None, use_trial=True, use_rho=False, use_pm1=False, verbose=False, visual=False)`
- [K01466] signature `sympy.core.numbers.Rational.gcd(self, other)`
- [K01467] signature `sympy.core.numbers.Rational.lcm(self, other)`
- [K01468] signature `sympy.core.numbers.Rational.as_numer_denom(self)`

## 3. docs/memory/sympy/core/numbers.part01.md

router: score=177.241, authority=current-state, freshness=stale-document (covered file changed: sympy/core/numbers.py)
source: `sympy/core/numbers.py`

- [K01408] signature `sympy.core.numbers.comp(z1, z2, tol=None)`
- [K01409] signature `sympy.core.numbers.mpf_norm(mpf, prec)`
- [K01410] signature `sympy.core.numbers.seterr(divide=False)`
- [K01411] signature `sympy.core.numbers._as_integer_ratio(p)`
- [K01412] signature `sympy.core.numbers._decimal_to_Rational_prec(dec)`
- [K01413] signature `sympy.core.numbers._literal_float(f)`
- [K01414] signature `sympy.core.numbers.igcd(*args)`
- [K01415] default `sympy.core.numbers.BIGBITS = 5000`
- [K01416] signature `sympy.core.numbers.igcd_lehmer(a, b)`
- [K01417] signature `sympy.core.numbers.ilcm(*args)`
- [K01418] signature `sympy.core.numbers.igcdex(a, b)`
- [K01419] signature `sympy.core.numbers.mod_inverse(a, m)`
- [K01420] signature `sympy.core.numbers.Number.invert(self, other, *gens, **args)`
- [K01421] signature `sympy.core.numbers.Number._as_mpf_val(self, prec)`
- [K01422] signature `sympy.core.numbers.Number._eval_evalf(self, prec)`
- [K01423] signature `sympy.core.numbers.Number._as_mpf_op(self, prec)`
- [K01424] signature `sympy.core.numbers.Number.floor(self)`
- [K01425] signature `sympy.core.numbers.Number.ceiling(self)`
- [K01426] signature `sympy.core.numbers.Number._eval_conjugate(self)`
- [K01427] signature `sympy.core.numbers.Number._eval_order(self, *symbols)`
- [K01428] signature `sympy.core.numbers.Number._eval_subs(self, old, new)`
- [K01429] signature `sympy.core.numbers.Number._eval_is_finite(self)`

## 4. docs/memory/sympy/core/numbers.part05.md

router: score=177.241, authority=current-state, freshness=stale-document (covered file changed: sympy/core/numbers.py)
source: `sympy/core/numbers.py`

- [K01489] signature `sympy.core.numbers.AlgebraicNumber.native_coeffs(self)`
- [K01490] signature `sympy.core.numbers.AlgebraicNumber.to_algebraic_integer(self)`
- [K01491] signature `sympy.core.numbers.AlgebraicNumber._eval_simplify(self, ratio, measure)`
- [K01492] signature `sympy.core.numbers.Zero._eval_power(self, expt)`
- [K01493] signature `sympy.core.numbers.Zero._eval_order(self, *symbols)`
- [K01494] signature `sympy.core.numbers.Zero.as_coeff_Mul(self, rational=False)`
- [K01495] signature `sympy.core.numbers.One._eval_power(self, expt)`
- [K01496] signature `sympy.core.numbers.One._eval_order(self, *symbols)`
- [K01497] signature `sympy.core.numbers.One.factors(limit=None, use_trial=True, use_rho=False, use_pm1=False, verbose=False, visual=False)`
- [K01498] signature `sympy.core.numbers.NegativeOne._eval_power(self, expt)`
- [K01499] signature `sympy.core.numbers.Infinity._latex(self, printer)`
- [K01500] signature `sympy.core.numbers.Infinity._eval_subs(self, old, new)`
- [K01501] signature `sympy.core.numbers.Infinity._eval_power(self, expt)`
- [K01502] signature `sympy.core.numbers.Infinity._as_mpf_val(self, prec)`
- [K01503] signature `sympy.core.numbers.Infinity._sage_(self)`
- [K01504] signature `sympy.core.numbers.Infinity.floor(self)`
- [K01505] signature `sympy.core.numbers.Infinity.ceiling(self)`
- [K01506] signature `sympy.core.numbers.NegativeInfinity._latex(self, printer)`

## 5. docs/memory/sympy/core/numbers.part04.md

router: score=173.261, authority=current-state, freshness=stale-document (covered file changed: sympy/core/numbers.py)
source: `sympy/core/numbers.py`

- [K01469] signature `sympy.core.numbers.Rational._sage_(self)`
- [K01470] signature `sympy.core.numbers.Rational.as_content_primitive(self, radical=False, clear=True)`
- [K01471] signature `sympy.core.numbers.Rational.as_coeff_Mul(self, rational=False)`
- [K01472] signature `sympy.core.numbers.Rational.as_coeff_Add(self, rational=False)`
- [K01473] signature `sympy.core.numbers._intcache_printinfo()`
- [K01474] signature `sympy.core.numbers.int_trace(f)`
- [K01475] signature `sympy.core.numbers.Integer._as_mpf_val(self, prec)`
- [K01476] signature `sympy.core.numbers.Integer._mpmath_(self, prec, rnd)`
- [K01477] signature `sympy.core.numbers.Integer.floor(self)`
- [K01478] signature `sympy.core.numbers.Integer.ceiling(self)`
- [K01479] signature `sympy.core.numbers.Integer._eval_is_odd(self)`
- [K01480] signature `sympy.core.numbers.Integer._eval_power(self, expt)`
- [K01481] signature `sympy.core.numbers.Integer._eval_is_prime(self)`
- [K01482] signature `sympy.core.numbers.Integer._eval_is_composite(self)`
- [K01483] signature `sympy.core.numbers.Integer.as_numer_denom(self)`
