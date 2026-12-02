# One stale note, end to end: `sympy__sympy-15011`

All values below are read from the recorded session
`runs/qwen4-max` (issue `sympy__sympy-15011`, arm `selective_stale`, seed 20261119) and from the
sympy history. Nothing is reconstructed.

## 1. The note is written at the old revision

- Old revision `s`: `888f16155784`, 2018-02-01.
- The memory builder records one claim per public signature. For `sympy/utilities/lambdify.py` it
  stores, among others:

  > `[K11901]` signature `sympy.utilities.lambdify.lambdify(args, expr, modules=None, printer=None, use_imps=True, dummify=True)`

  At `s` this is true: `dummify` defaults to `True`.

## 2. The repository changes

- Task revision `t`: `b7c5ba2bf3ff`, 2018-08-02, 182 days and 1,834 commits after `s`.
- Commit `65cc6fb1ef` (2018-05-17, "Further changes for lambdify to generate full functions")
  changes the default to `dummify=False`. Between `s` and `t` the file changes by 273 added and 46
  removed lines.
- Nobody updates the note. At `t` claim `K11901` is wrong.

## 3. The task arrives

The issue is "lambdify does not work with certain MatrixSymbol names even with dummify=True". The
reference fix is in `sympy/utilities/lambdify.py`, in the code that decides when arguments are
replaced by dummy names. The stale claim is about the same function and the same option.

## 4. Retrieval puts the stale note in front of the agent

The router selects five memory documents for the issue text, 85 claims, 7,420 bytes. The first
document is `docs/memory/sympy/utilities/lambdify.part01.md`, which contains `K11901`. This packet,
unchanged, is what the `static_stale` arm receives.

## 5. What triggers re-validation

The released helper compares `s` and `t` and marks every routed document whose source file changed.
Here 65 claims sit in such documents; these are the suspects. The checker examines suspects in
retrieval order until its budget of three checks is used:

| Claim | Check against the source at `t` | Status | Action |
|---|---|---|---|
| `K11900` `_import(module, reload='False')` | line 103 matches | supported | reuse |
| `K11901` `lambdify(..., dummify=True)` | line 166: `def lambdify(args, expr, modules=None, printer=None, use_imps=True, dummify=False)` | contradicted | repair |
| `K11902` `_module_present(modname, modlist)` | line 489 matches | supported | reuse |

The other 62 suspects are skipped ("check budget exhausted"). The three checks take 8 ms and are
charged as three of the session's 30 actions.

## 6. What the coding agent finally sees

The `selective_stale` arm receives the same packet with three lines changed and a legend added
(8,514 bytes):

> `[K11900]` signature `sympy.utilities.lambdify._import(module, reload='False')`  [checked: supported]
> `[K11901]` signature `sympy.utilities.lambdify.lambdify(args, expr, modules=None, printer=None, use_imps=True, dummify=False)`  [repaired from the current source]
> `[K11902]` signature `sympy.utilities.lambdify._module_present(modname, modlist)`  [checked: supported]

Every other claim is unchanged and unmarked.

## 7. Outcome

| Arm | Sees | Actions | Official grade |
|---|---|---:|---|
| `source_only` | no note | 4 | unresolved |
| `static_stale` | `dummify=True` (stale) | 11 | resolved |
| `selective_stale` | `dummify=False` (repaired) | 13 (3 are checks) | resolved |

The repair is correct and concerns the code the fix changes, but it does not change the outcome:
the agent with the stale claim also resolves the issue, because it reads `lambdify.py` before
editing it. This is the pattern in the whole package: the checker corrects relevant claims, and a
solver that reads the source does not depend on the correction.
