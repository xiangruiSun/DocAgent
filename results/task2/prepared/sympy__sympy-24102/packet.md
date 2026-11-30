# Repository memory packet

Recorded at revision c07abcc94e5b. The repository may have changed since.

## 1. docs/memory/sympy/parsing/mathematica.part01.md

router: score=199.492, authority=current-state, freshness=no finding
source: `sympy/parsing/mathematica.py`

- [K13581] signature `sympy.parsing.mathematica.mathematica(s, additional_translations=None)`
- [K13582] signature `sympy.parsing.mathematica.parse_mathematica(s)`
- [K13583] signature `sympy.parsing.mathematica._parse_Function(*args)`
- [K13584] signature `sympy.parsing.mathematica._deco(cls)`
- [K13585] signature `sympy.parsing.mathematica.MathematicaParser._initialize_class(cls)`
- [K13586] signature `sympy.parsing.mathematica.MathematicaParser.__init__(self, additional_translations=None)`
- [K13587] signature `sympy.parsing.mathematica.MathematicaParser._compile_dictionary(cls, dic)`
- [K13588] signature `sympy.parsing.mathematica.MathematicaParser._convert_function(self, s)`
- [K13589] signature `sympy.parsing.mathematica.MathematicaParser._convert_one_function(self, s, fm, args, bgn, end)`
- [K13590] signature `sympy.parsing.mathematica.MathematicaParser._get_args(cls, m)`
- [K13591] signature `sympy.parsing.mathematica.MathematicaParser._replace(cls, s, bef)`
- [K13592] signature `sympy.parsing.mathematica.MathematicaParser._apply_rules(cls, s, bef)`
- [K13593] signature `sympy.parsing.mathematica.MathematicaParser._check_input(cls, s)`
- [K13594] signature `sympy.parsing.mathematica.MathematicaParser._parse_old(self, s)`
- [K13595] signature `sympy.parsing.mathematica.MathematicaParser.parse(self, s)`
- [K13596] signature `sympy.parsing.mathematica.MathematicaParser._get_neg(cls, x)`
- [K13597] signature `sympy.parsing.mathematica.MathematicaParser._get_inv(cls, x)`

## 2. docs/memory/sympy/parsing/mathematica.part02.md

router: score=191.662, authority=current-state, freshness=no finding
source: `sympy/parsing/mathematica.py`

- [K13598] signature `sympy.parsing.mathematica.MathematicaParser._get_tokenizer(self)`
- [K13599] signature `sympy.parsing.mathematica.MathematicaParser._from_mathematica_to_tokens(self, code: str)`
- [K13600] signature `sympy.parsing.mathematica.MathematicaParser._is_op(self, token: tUnion[str, list])`
- [K13601] signature `sympy.parsing.mathematica.MathematicaParser._is_valid_star1(self, token: tUnion[str, list])`
- [K13602] signature `sympy.parsing.mathematica.MathematicaParser._is_valid_star2(self, token: tUnion[str, list])`
- [K13603] signature `sympy.parsing.mathematica.MathematicaParser._from_tokens_to_fullformlist(self, tokens: list)`
- [K13604] signature `sympy.parsing.mathematica.MathematicaParser._util_remove_newlines(self, lines: list, tokens: list, inside_enclosure: bool)`
- [K13605] signature `sympy.parsing.mathematica.MathematicaParser._util_add_missing_asterisks(self, tokens: list)`
- [K13606] signature `sympy.parsing.mathematica.MathematicaParser._parse_after_braces(self, tokens: list, inside_enclosure: bool=False)`
- [K13607] signature `sympy.parsing.mathematica.MathematicaParser._check_op_compatible(self, op1: str, op2: str)`
- [K13608] signature `sympy.parsing.mathematica.MathematicaParser._from_fullform_to_fullformlist(self, wmexpr: str)`
- [K13609] signature `sympy.parsing.mathematica.MathematicaParser._from_fullformlist_to_fullformsympy(self, pylist: list)`

## 3. docs/memory/sympy/parsing/mathematica.part03.md

router: score=191.662, authority=current-state, freshness=no finding
source: `sympy/parsing/mathematica.py`

- [K13610] signature `sympy.parsing.mathematica.MathematicaParser._from_fullformlist_to_sympy(self, full_form_list)`
- [K13611] signature `sympy.parsing.mathematica.MathematicaParser._from_fullformsympy_to_sympy(self, mform)`

## 4. docs/memory/sympy/printing/mathematica.part01.md

router: score=142.803, authority=current-state, freshness=no finding
source: `sympy/printing/mathematica.py`

- [K19220] signature `sympy.printing.mathematica.MCodePrinter.__init__(self, settings={})`
- [K19221] signature `sympy.printing.mathematica.MCodePrinter._format_code(self, lines)`
- [K19222] signature `sympy.printing.mathematica.MCodePrinter._print_Pow(self, expr)`
- [K19223] signature `sympy.printing.mathematica.MCodePrinter._print_Mul(self, expr)`
- [K19224] signature `sympy.printing.mathematica.MCodePrinter._print_Relational(self, expr)`
- [K19225] signature `sympy.printing.mathematica.MCodePrinter._print_Zero(self, expr)`
- [K19226] signature `sympy.printing.mathematica.MCodePrinter._print_One(self, expr)`
- [K19227] signature `sympy.printing.mathematica.MCodePrinter._print_NegativeOne(self, expr)`
- [K19228] signature `sympy.printing.mathematica.MCodePrinter._print_Half(self, expr)`
- [K19229] signature `sympy.printing.mathematica.MCodePrinter._print_ImaginaryUnit(self, expr)`
- [K19230] signature `sympy.printing.mathematica.MCodePrinter._print_Infinity(self, expr)`
- [K19231] signature `sympy.printing.mathematica.MCodePrinter._print_NegativeInfinity(self, expr)`
- [K19232] signature `sympy.printing.mathematica.MCodePrinter._print_ComplexInfinity(self, expr)`
- [K19233] signature `sympy.printing.mathematica.MCodePrinter._print_NaN(self, expr)`
- [K19234] signature `sympy.printing.mathematica.MCodePrinter._print_Exp1(self, expr)`
- [K19235] signature `sympy.printing.mathematica.MCodePrinter._print_Pi(self, expr)`

## 5. docs/memory/sympy/printing/mathematica.part02.md

router: score=142.803, authority=current-state, freshness=no finding
source: `sympy/printing/mathematica.py`

- [K19236] signature `sympy.printing.mathematica.MCodePrinter._print_GoldenRatio(self, expr)`
- [K19237] signature `sympy.printing.mathematica.MCodePrinter._print_TribonacciConstant(self, expr)`
- [K19238] signature `sympy.printing.mathematica.MCodePrinter._print_EulerGamma(self, expr)`
- [K19239] signature `sympy.printing.mathematica.MCodePrinter._print_Catalan(self, expr)`
- [K19240] signature `sympy.printing.mathematica.MCodePrinter._print_list(self, expr)`
- [K19241] signature `sympy.printing.mathematica.MCodePrinter._print_ImmutableDenseMatrix(self, expr)`
- [K19242] signature `sympy.printing.mathematica.MCodePrinter._print_ImmutableSparseMatrix(self, expr)`
- [K19243] signature `sympy.printing.mathematica.MCodePrinter._print_ImmutableDenseNDimArray(self, expr)`
- [K19244] signature `sympy.printing.mathematica.MCodePrinter._print_ImmutableSparseNDimArray(self, expr)`
- [K19245] signature `sympy.printing.mathematica.MCodePrinter._print_Function(self, expr)`
- [K19246] signature `sympy.printing.mathematica.MCodePrinter._print_LambertW(self, expr)`
- [K19247] signature `sympy.printing.mathematica.MCodePrinter._print_Integral(self, expr)`
- [K19248] signature `sympy.printing.mathematica.MCodePrinter._print_Sum(self, expr)`
- [K19249] signature `sympy.printing.mathematica.MCodePrinter._print_Derivative(self, expr)`
- [K19250] signature `sympy.printing.mathematica.MCodePrinter._get_comment(self, text)`
