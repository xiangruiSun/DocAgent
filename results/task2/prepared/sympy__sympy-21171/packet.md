# Repository memory packet

Recorded at revision 2b26a416b9d3. The repository may have changed since.

## 1. docs/memory/sympy/physics/continuum_mechanics/beam.part01.md

router: score=321.16, authority=current-state, freshness=no finding
source: `sympy/physics/continuum_mechanics/beam.py`

- [K13536] signature `sympy.physics.continuum_mechanics.beam.Beam.__init__(self, length, elastic_modulus, second_moment, area=Symbol('A'), variable=Symbol('x'), base_char='C')`
- [K13537] signature `sympy.physics.continuum_mechanics.beam.Beam.reaction_loads(self)`
- [K13538] signature `sympy.physics.continuum_mechanics.beam.Beam.boundary_conditions(self)`
- [K13539] signature `sympy.physics.continuum_mechanics.beam.Beam.join(self, beam, via='fixed')`
- [K13540] signature `sympy.physics.continuum_mechanics.beam.Beam.apply_support(self, loc, type='fixed')`
- [K13541] signature `sympy.physics.continuum_mechanics.beam.Beam.apply_load(self, value, start, order, end=None)`
- [K13542] signature `sympy.physics.continuum_mechanics.beam.Beam.remove_load(self, value, start, order, end=None)`
- [K13543] signature `sympy.physics.continuum_mechanics.beam.Beam.load(self)`
- [K13544] signature `sympy.physics.continuum_mechanics.beam.Beam.applied_loads(self)`
- [K13545] signature `sympy.physics.continuum_mechanics.beam.Beam._solve_hinge_beams(self, *reactions)`
- [K13546] signature `sympy.physics.continuum_mechanics.beam.Beam.solve_for_reaction_loads(self, *reactions)`
- [K13547] signature `sympy.physics.continuum_mechanics.beam.Beam.shear_force(self)`
- [K13548] signature `sympy.physics.continuum_mechanics.beam.Beam.max_shear_force(self)`
- [K13549] signature `sympy.physics.continuum_mechanics.beam.Beam.bending_moment(self)`

## 2. docs/memory/sympy/physics/continuum_mechanics/beam.part03.md

router: score=299.893, authority=current-state, freshness=no finding
source: `sympy/physics/continuum_mechanics/beam.py`

- [K13565] signature `sympy.physics.continuum_mechanics.beam.Beam3D.load_vector(self)`
- [K13566] signature `sympy.physics.continuum_mechanics.beam.Beam3D.moment_load_vector(self)`
- [K13567] signature `sympy.physics.continuum_mechanics.beam.Beam3D.boundary_conditions(self)`
- [K13568] signature `sympy.physics.continuum_mechanics.beam.Beam3D.polar_moment(self)`
- [K13569] signature `sympy.physics.continuum_mechanics.beam.Beam3D.apply_load(self, value, start, order, dir='y')`
- [K13570] signature `sympy.physics.continuum_mechanics.beam.Beam3D.apply_moment_load(self, value, start, order, dir='y')`
- [K13571] signature `sympy.physics.continuum_mechanics.beam.Beam3D.apply_support(self, loc, type='fixed')`
- [K13572] signature `sympy.physics.continuum_mechanics.beam.Beam3D.solve_for_reaction_loads(self, *reaction)`
- [K13573] signature `sympy.physics.continuum_mechanics.beam.Beam3D.shear_force(self)`
- [K13574] signature `sympy.physics.continuum_mechanics.beam.Beam3D.axial_force(self)`
- [K13575] signature `sympy.physics.continuum_mechanics.beam.Beam3D.shear_stress(self)`
- [K13576] signature `sympy.physics.continuum_mechanics.beam.Beam3D.axial_stress(self)`
- [K13577] signature `sympy.physics.continuum_mechanics.beam.Beam3D.bending_moment(self)`
- [K13578] signature `sympy.physics.continuum_mechanics.beam.Beam3D.torsional_moment(self)`
- [K13579] signature `sympy.physics.continuum_mechanics.beam.Beam3D.solve_slope_deflection(self)`

## 3. docs/memory/sympy/physics/continuum_mechanics/beam.part02.md

router: score=260.347, authority=current-state, freshness=no finding
source: `sympy/physics/continuum_mechanics/beam.py`

- [K13550] signature `sympy.physics.continuum_mechanics.beam.Beam.max_bmoment(self)`
- [K13551] signature `sympy.physics.continuum_mechanics.beam.Beam.point_cflexure(self)`
- [K13552] signature `sympy.physics.continuum_mechanics.beam.Beam.slope(self)`
- [K13553] signature `sympy.physics.continuum_mechanics.beam.Beam.deflection(self)`
- [K13554] signature `sympy.physics.continuum_mechanics.beam.Beam.max_deflection(self)`
- [K13555] signature `sympy.physics.continuum_mechanics.beam.Beam.shear_stress(self)`
- [K13556] signature `sympy.physics.continuum_mechanics.beam.Beam.plot_shear_force(self, subs=None)`
- [K13557] signature `sympy.physics.continuum_mechanics.beam.Beam.plot_bending_moment(self, subs=None)`
- [K13558] signature `sympy.physics.continuum_mechanics.beam.Beam.plot_slope(self, subs=None)`
- [K13559] signature `sympy.physics.continuum_mechanics.beam.Beam.plot_deflection(self, subs=None)`
- [K13560] signature `sympy.physics.continuum_mechanics.beam.Beam.plot_loading_results(self, subs=None)`
- [K13561] signature `sympy.physics.continuum_mechanics.beam.Beam.draw(self, pictorial=True)`
- [K13562] signature `sympy.physics.continuum_mechanics.beam.Beam._draw_load(self, pictorial, length, l)`
- [K13563] signature `sympy.physics.continuum_mechanics.beam.Beam._draw_supports(self, length, l)`
- [K13564] signature `sympy.physics.continuum_mechanics.beam.Beam3D.__init__(self, length, elastic_modulus, shear_modulus, second_moment, area, variable=Symbol('x'))`

## 4. docs/memory/sympy/physics/continuum_mechanics/beam.part04.md

router: score=255.011, authority=current-state, freshness=no finding
source: `sympy/physics/continuum_mechanics/beam.py`

- [K13580] signature `sympy.physics.continuum_mechanics.beam.Beam3D.slope(self)`
- [K13581] signature `sympy.physics.continuum_mechanics.beam.Beam3D.deflection(self)`
- [K13582] signature `sympy.physics.continuum_mechanics.beam.Beam3D._plot_shear_force(self, dir, subs=None)`
- [K13583] signature `sympy.physics.continuum_mechanics.beam.Beam3D.plot_shear_force(self, dir='all', subs=None)`

## 5. docs/memory/sympy/printing/latex.part01.md

router: score=223.808, authority=current-state, freshness=stale-document (covered file changed: sympy/printing/latex.py)
source: `sympy/printing/latex.py`

- [K18164] signature `sympy.printing.latex.latex_escape(s)`
- [K18165] signature `sympy.printing.latex.LatexPrinter.__init__(self, settings=None)`
- [K18166] signature `sympy.printing.latex.LatexPrinter._add_parens(self, s)`
- [K18167] signature `sympy.printing.latex.LatexPrinter._add_parens_lspace(self, s)`
- [K18168] signature `sympy.printing.latex.LatexPrinter.parenthesize(self, item, level, is_neg=False, strict=False)`
- [K18169] signature `sympy.printing.latex.LatexPrinter.parenthesize_super(self, s)`
- [K18170] signature `sympy.printing.latex.LatexPrinter.doprint(self, expr)`
- [K18171] signature `sympy.printing.latex.LatexPrinter._needs_brackets(self, expr)`
- [K18172] signature `sympy.printing.latex.LatexPrinter._needs_function_brackets(self, expr)`
- [K18173] signature `sympy.printing.latex.LatexPrinter._needs_mul_brackets(self, expr, first=False, last=False)`
- [K18174] signature `sympy.printing.latex.LatexPrinter._needs_add_brackets(self, expr)`
- [K18175] signature `sympy.printing.latex.LatexPrinter._mul_is_clean(self, expr)`
- [K18176] signature `sympy.printing.latex.LatexPrinter._pow_is_clean(self, expr)`
- [K18177] signature `sympy.printing.latex.LatexPrinter._do_exponent(self, expr, exp)`
- [K18178] signature `sympy.printing.latex.LatexPrinter._print_Basic(self, expr)`
- [K18179] signature `sympy.printing.latex.LatexPrinter._print_bool(self, e)`
- [K18180] signature `sympy.printing.latex.LatexPrinter._print_NoneType(self, e)`
