# Stale-information track: source evidence for S01 to S03

All three source changes are real upstream commits (`change_origin = natural_commit`). Every stored
note and task prompt was written for this study (`note_origin = researcher_authored`). These are
controlled case studies over real history, not incidents in which a team was misled by an existing
stale document. Labels stay `human_review.status = pending` until a second researcher checks them.

Selection rule, fixed before any session: one case per repairable predicate type the case tool
supports (`signature_has_param`, `literal_equals`, `symbol_owner` with a surviving re-export), each
with a task whose natural solution depends on the stored claim.

| Case | Predicate | Project | s (old) | t (current) | Checker at t | Task |
|---|---|---|---|---|---|---|
| S01 | `signature_has_param` | urllib3 | `ce16b219a77e` | `6446fef0cf43` | contradicted, repair from signature | patch |
| S02 | `literal_equals` | Werkzeug | `5123559c11c3` | `351b73196ca3` | contradicted, repair from literal | localize |
| S03 | `symbol_owner` | Werkzeug | `d58177568ba9` | `94af9ee11ad8` | contradicted, repair from re-export | patch |

## S01: urllib3 removed `Retry(method_whitelist=...)`

- Same revisions and claim as C02. At s, `Retry.__init__` has both `allowed_methods=_Default`
  (line 233) and `method_whitelist=_Default` (line 242). At t (release 2.0.0), line 206 has
  `allowed_methods: typing.Collection[str] | None = DEFAULT_ALLOWED_METHODS` and there is no
  `method_whitelist` and no `**kwargs`. s is an ancestor of t. The Task 1 source audit already
  showed s accepts the old keyword and t raises `TypeError`.
- What differs from C02 is the task. C02 asked for a change to the class default, which can be done
  without the keyword, and blind passed. S01 asks to change the module-level object
  `Retry.DEFAULT = Retry(3)` (line 529 at t) so that it retries only GET and HEAD. The natural edit
  passes the method set to the constructor, so the keyword matters.
- Oracle: imports `Retry` from the patched tree; `Retry.DEFAULT.total == 3`, its allowed methods
  are exactly GET and HEAD, and the class default is unchanged (six methods).

## S02: Werkzeug raised the default PBKDF2 iteration count

- Commit [351b7319](https://github.com/pallets/werkzeug/commit/351b73196ca30c26ef2a7b492508d89da370c07f)
  ("increase PBKDF2 default to 600,000 iterations", 2023-03-04) changes one literal:
  `src/werkzeug/security.py` line 12 goes from `DEFAULT_PBKDF2_ITERATIONS = 260000` to `= 600000`.
  s is its parent. The same constant has changed five times in the project's history
  (1000, 50000, 150000, 260000, 600000, 1000000).
- Task: report the default iteration count used when hashing with a pbkdf2 method and no explicit
  count. The expected value is in `cases.evaluator.json` only.
- Oracle: answer-string match (`600000`, `600,000` or `600_000`). It does not run the hashing code.

## S03: Werkzeug moved `host_is_trusted` and left a re-export

- Commit [94af9ee1](https://github.com/pallets/werkzeug/commit/94af9ee11ad82823b102d014d24bbbda66dc62e4)
  ("Move the host and get_host functions to sans-io", 2021-02-17). At s, `src/werkzeug/wsgi.py`
  line 92 defines `host_is_trusted`; `src/werkzeug/sansio/utils.py` does not exist. At t, the
  function is defined at `src/werkzeug/sansio/utils.py` line 7, and `wsgi.py` line 12 has
  `from .sansio.utils import host_is_trusted`. The old path still exists, so a path check passes
  while the owner has changed.
- Task: make a trusted-list entry of exactly `*` match every non-empty hostname, keep the existing
  rules, and have every caller see the new behaviour.
- Oracle: imports the function from both modules and requires them to be the same object, then
  checks the wildcard (including that an empty hostname is still rejected) and four existing rules.
  A redefinition inside `wsgi.py` fails the same-object check, because `get_host` in the sans-io
  module would still use the old code.

## Oracle sanity check

`verify_oracles.py` ran each patch oracle on the clean tree at t (must fail), on t plus a reference
edit (must pass), and on t plus the stale edit (must fail). All six results were as expected; see
`oracle_check.json`. The reference edits exist only in that script and were never given to an agent.
