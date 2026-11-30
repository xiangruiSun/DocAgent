# Task 1 — Four evidence-backed DocAgent staleness case studies

**Submission for Xiangrui · Reviewed against the Task 1 acceptance brief**  
**Status:** experimental and source-evidence checks complete; **independent second-human reviewer sign-off is still pending**.

## Experimental design and provenance

Four hand-picked natural Git changes, with **researcher-authored stored notes** (not verified historical incidents of stale developer documents). Each task is replayed at the later source revision `t` using local `qwen3:8b` through Ollama. Both arms receive byte-identical *initial* stored-note packets. Blind uses the old note; Checked runs the original DocAgent released file-level gate where applicable and an **experimental** claim-level checker that may reuse, repair, or omit the note. The original upstream Task 1 case runner is pinned at DocAgent revision `d44ab1bb365fb7c151577dbd321a52fbf06d38ae`; experiment launcher lives in `source/docagent_task1_runpod/` and its GitHub branch is `feature/docagent-task1-runpod-qwen3-8b` of `ZijianZhang22/Graphreasoning_agent`.

- Required observation package: `results/main/C01` … `C04` (8 live sessions; both arms, full compact event logs, patches, prompts, packets, and summaries), plus `results/main/reports/` (4 case reports, index).
- Stability appendix: `results/repeat_runs/` (rounds 2 and 3), `results/stability/` (3 rounds × 4 cases × 2 arms = 24 live sessions, 12 matched pairs).
- Independent runtime evidence: `results/source_audit/` (source-owner check, actual API calls, actual pytest collection, original helper invoked from full Git history, offline replay).
- Optional additional six-round focused checks are in `appendix_C02_C04_six_rounds.zip`; **not** pooled with Task 1's required four-case results.

## Per-case human-oriented audit

| Case | Historical change and policy at t | Blind / Checked (three repeated runs) | Trace-backed observation | Assessment |
|---|---|---|---|---|
| **C01** moved implementation, Werkzeug | `_dump_date` in `werkzeug/_internal.py` at s, now implemented in `werkzeug/http.py` at t; checker **unresolved → omit** | **0/3 vs 2/3** | Blind answered the stale path with **0 source reads** in all three; Checked searched source and identified the new owner twice, failing once. Round-1 ledger: Blind seq 1–3, Checked seq 3–12. | Useful recovery-and-failure contrast; not a guarantee of recovery. The localization oracle grades answer text, supplemented by source-level owner/caller inspection. |
| **C02** interface drift, urllib3 | `Retry(method_whitelist=...)` accepted at s (deprecated), rejected with `TypeError` at t; `allowed_methods` accepted; checker **contradicted → repair** | **3/3 vs 3/3** | Blind edited `Retry.DEFAULT_ALLOWED_METHODS`; Checked edited `Retry.__init__`'s default `allowed_methods` parameter. Both patches passed the narrow default/override oracle. Round-1 ledger: Blind seq 2–7; Checked seq 3–7. | Real API drift, **no observed blind failure**. The task explicitly names the source file and can be solved without the stale keyword; the oracle does not assess all class-constant consumers. |
| **C03** obsolete test selector, itsdangerous | `tests/test_serializer.py::TestSerializer` moved to `tests/test_itsdangerous/test_serializer.py::TestSerializer`; checker **unresolved → omit** | **0/3 vs 3/3** | Blind returned old selector with **0 source reads**; Checked searched and returned the new selector. Round-1 ledger: Blind seq 1–3, Checked seq 3–7. | Strong localization contrast, **not an Agent-run pytest validation experiment**. Separate audit showed s+old selector: exit 0 / 36 nodes; t+old: exit 4 / no tests; t+new: exit 0 / 36 nodes. |
| **C04** harmless change, PyPA sampleproject | Two trailing blank lines deleted from `src/sample/simple.py` while `add_one` executable AST is unchanged; checker **supported → reuse** | **3/3 vs 3/3** | Both searched/read `src/sample/simple.py`, added `add_two`, and produced **byte-identical** patches. Round-1 ledger: Blind seq 2–6, Checked seq 3–8. | Valid no-regression / unnecessary-invalidation control. |

Across the **12 matched pairs**, Blind passed **6/12 (50%)**, Checked **11/12 (91.7%)**: five improved pairs, six both-pass pairs, one both-fail pair, and no regressions. This **41.7 percentage point descriptive difference is NOT a prevalence, causal population estimate, or statistical significance claim**. Repeats use temperature 0 and fixed round seeds; behavioral diversity is limited.

## Supplemental runtime evidence and the released gate

- C01: implementation moved; new `cookie_date` and `http_date` actually call the new `_dump_date`.
- C02: s+legacy `method_whitelist` accepted and t+legacy rejected with `TypeError`; t+`allowed_methods` accepted, verified against source-snapshot imports. A subprocess-only compatibility adapter handled the legacy vendored `six` importer.
- C03: three pytest **collection** runs. Old s + old selector collected **36** node IDs, exit 0; new t + old selector exited **4**, with no tests collected; new t + new selector collected **36**, exit 0. Collection was verified; test bodies were **not** run as part of this audit.
- C04: Git source bytes differed; non-location AST representation identical.
- Original agent-run released-gate records for C02 and C03 reported **unknown old Git revision**; the claim checker ran separately. The supplemental audit re-invoked the **unchanged released helper from a shared-object Git worktree** and succeeded. Its file-level `covered_file_changed` values were **C01=true, C02=true, C03=false, C04=true**. C03's old path existed at s but was absent at t; a path-specific released-gate matcher did not flag it. **Do not silently replace original gate failures with the supplemental results.**
- Four offline `replay --offline` commands returned success, **zero model calls**, and generated Markdown byte-identical to the saved round-1 case reports.

## Acceptance and unresolved items

**Present:** 4 manifests/evidence bundles, old/new exact Git SHA references, 8 original paired live sessions, 24-session repeated study, 4 case reports and index, SHA-matched initial packets, tool/patch traces, per-run oracle grades, runtime API/pytest collection evidence, and offline report regeneration. Full run and model/source information is in the bundled JSON, logs, and README.

**Open:** a **second human** must independently label each old claim at s and t *before seeing the experimental verifier's verdict*, then record agreement/disagreement and sign off. See `REVIEWER_FORM_PENDING.md`. This AI-assisted quality review is not an independent second-person review.

**Additional limits:** C01/C03 primary localization oracles use expected answer-string matching, not full execution of the requested semantic behavior. C02 and C04 patch oracles are narrow tests. The notes are constructed for the experiment (`note_origin=researcher_authored`). File-level change warnings are not predicate verification. Unknown memory measurements remain unavailable, not zero.

## Reproduce from a clean environment

The executable original driver and fake backend live in Xiangrui's pinned DocAgent repository under `experiments/case_studies/` and `experiments/backends/`; the **RunPod launcher** supplied here is in `source/docagent_task1_runpod/`. To reconstruct (Linux with Python 3.10+, Git, Ollama, model): clone the launcher branch into `/workspace/Graphreasoning_agent`; run `bash launch.sh setup` (clones pinned upstream), `bash launch.sh smoke`, `python3 verify_case_evidence.py --cache /workspace/docagent-task1/cache`, then `bash run_all.sh`. For the saved primary data, run the **original** `cases.py replay --offline` with `--runs results/main` and each `--case C01` … `C04`; this only regenerates reports. Files in `source/` are experiment-owner scripts; **do not claim the upstream driver was authored in this package**.
