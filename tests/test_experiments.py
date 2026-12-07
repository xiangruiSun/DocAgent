"""Regression tests for the evaluation pipeline under experiments/.

No network, no model, no Docker. The tool-loop adapter is driven by a local
stub endpoint, and harness reports are synthetic files in the harness's
format. Nothing here is, or may be reported as, a live result.
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPERIMENTS = ROOT / "experiments"
BENCH = EXPERIMENTS / "paired_runs" / "bench.py"
CASES = EXPERIMENTS / "case_studies" / "cases.py"
sys.path.insert(0, str(EXPERIMENTS / "paired_runs"))
sys.path.insert(0, str(EXPERIMENTS / "backends"))

from prlib import checker, grading, memory, runner, util  # noqa: E402
import toolloop_agent  # noqa: E402


def call(*argv: str, cwd: Path | None = None) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, *argv], cwd=cwd, text=True, encoding="utf-8", errors="replace", stdout=subprocess.PIPE, stderr=subprocess.PIPE)


def tool_call(name: str, **arguments) -> dict:
    return {"choices": [{"message": {"role": "assistant", "content": "", "tool_calls": [{"id": "c1", "type": "function", "function": {"name": name, "arguments": json.dumps(arguments)}}]}}], "usage": {"prompt_tokens": 10, "completion_tokens": 2}}


class StubEndpoint:
    """A scripted /chat/completions endpoint. Not a model."""

    def __init__(self, script: list[dict], delay: float = 0.0):
        outer = self
        self.script, self.delay, self.requests = list(script), delay, []

        class Handler(BaseHTTPRequestHandler):
            def do_POST(self):  # noqa: N802
                body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                outer.requests.append(body)
                time.sleep(outer.delay)
                reply = outer.script.pop(0) if outer.script else tool_call("finish", answer="script exhausted")
                data = json.dumps(reply).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)

            def log_message(self, *_):
                return

        self.server = HTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.url = f"http://127.0.0.1:{self.server.server_port}"

    def close(self) -> None:
        self.server.shutdown()
        self.server.server_close()


class ToolLoopTest(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.base = Path(self.temp.name)
        self.workspace = self.base / "ws"
        (self.workspace / "pkg").mkdir(parents=True)
        (self.workspace / ".git").mkdir()
        (self.workspace / ".git" / "config").write_text("hidden", encoding="utf-8")
        (self.workspace / "pkg" / "a.py").write_text("x = 1\n", encoding="utf-8")
        (self.base / "secret.txt").write_text("REFERENCE-PATCH", encoding="utf-8")
        (self.base / "prompt.txt").write_text("Fix it.", encoding="utf-8")

    def tearDown(self) -> None:
        self.temp.cleanup()

    def run_script(self, script: list[dict], max_actions: int = 8, time_s: float = 30, delay: float = 0.0, read_only: bool = False) -> tuple[dict, list[dict], StubEndpoint]:
        stub = StubEndpoint(script, delay)
        try:
            request = {"run_id": "t", "workspace": str(self.workspace), "issue_text": "issue", "role": "implementer", "prompt_path": str(self.base / "prompt.txt"), "context_paths": [], "limits": {"time_s": time_s, "max_actions": max_actions}, "read_only": read_only, "out": {"events": str(self.base / "events.jsonl"), "result": str(self.base / "result.json")}, "backend": {"api_style": "openai", "base_url": stub.url, "model": "stub"}}
            result = toolloop_agent.run(request)
        finally:
            stub.close()
        return result, util.read_jsonl(self.base / "events.jsonl"), stub

    def test_hidden_files_cannot_be_read(self) -> None:
        result, events, _ = self.run_script([tool_call("read_file", path="../secret.txt"), tool_call("read_file", path=str(self.base / "secret.txt")), tool_call("read_file", path=".git/config"), tool_call("search", pattern="REFERENCE"), tool_call("finish", answer="done")])
        calls = [e for e in events if e["type"] == "tool_call"]
        self.assertEqual([c["ok"] for c in calls[:3]], [False, False, False])
        self.assertTrue(all("REFERENCE-PATCH" not in json.dumps(e) and "hidden" not in e.get("result", "") for e in events))
        self.assertEqual(calls[3]["result"], "no matches")
        self.assertEqual(result["status"], "completed")

    def test_edit_is_real_and_usage_is_provider_reported(self) -> None:
        result, events, _ = self.run_script([tool_call("replace_in_file", path="pkg/a.py", old_text="x = 1", new_text="x = 2"), tool_call("finish", answer="changed")])
        self.assertEqual((self.workspace / "pkg" / "a.py").read_text(encoding="utf-8"), "x = 2\n")
        self.assertEqual(result["usage"]["input_tokens"], 20)
        self.assertEqual(result["usage"]["source"], "provider_reported")
        self.assertTrue(result["is_live"])  # the adapter is a live adapter; the stub is what makes this a test

    def test_action_limit_is_enforced(self) -> None:
        script = [tool_call("read_file", path="pkg/a.py")] * 6
        result, events, stub = self.run_script(script, max_actions=2)
        self.assertEqual(result["actions"], 2)
        self.assertEqual(result["status"], "action_limit")
        self.assertEqual(len([e for e in events if e["type"] == "tool_call"]), 2)
        offered = [[t["function"]["name"] for t in r["tools"]] for r in stub.requests]
        self.assertEqual(offered[2], ["finish"])  # after the cap only finish is offered

    def test_read_only_role_cannot_edit(self) -> None:
        result, events, _ = self.run_script([tool_call("replace_in_file", path="pkg/a.py", old_text="x = 1", new_text="x = 9"), tool_call("finish", answer="x")], read_only=True)
        self.assertEqual((self.workspace / "pkg" / "a.py").read_text(encoding="utf-8"), "x = 1\n")
        self.assertFalse([e for e in events if e["type"] == "tool_call"][0]["ok"])

    def test_deadline_is_a_recorded_terminal_state(self) -> None:
        result, events, _ = self.run_script([tool_call("read_file", path="pkg/a.py")] * 5, time_s=1.5, delay=1.0)
        self.assertEqual(result["status"], "budget_exhausted")
        self.assertEqual(events[-1]["type"], "terminal")


class CheckerTest(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.tree = Path(self.temp.name)
        (self.tree / "m.py").write_text("LIMIT = 5\n\n\ndef f(a, b=1):\n    return a\n\n\ndef g(x):\n    return x\n", encoding="utf-8")
        self.claims = {c["symbol"]: c for c in memory.build_claims(self.tree, "s" * 40)["claims"]}

    def tearDown(self) -> None:
        self.temp.cleanup()

    def test_harmless_edit_preserves_a_supported_claim(self) -> None:
        (self.tree / "m.py").write_text("LIMIT = 5\n\n\ndef f(a, b=1):\n    # only a comment changed\n    return a\n\n\ndef g(x):\n    return x\n", encoding="utf-8")
        result = checker.check_claim(self.claims["m.f"], self.tree)
        self.assertEqual((result["status"], checker.policy_action(result)), ("supported", "reuse"))
        self.assertEqual(checker.check_claim(self.claims["m.LIMIT"], self.tree)["status"], "supported")

    def test_changed_signature_is_repaired_from_current_source(self) -> None:
        (self.tree / "m.py").write_text("LIMIT = 7\n\n\ndef f(a, c=1):\n    return a\n", encoding="utf-8")
        result = checker.check_claim(self.claims["m.f"], self.tree)
        self.assertEqual((result["status"], checker.policy_action(result)), ("contradicted", "repair"))
        self.assertIn("m.f(a, c=1)", result["repair_text"])
        self.assertEqual(checker.policy_action(checker.check_claim(self.claims["m.LIMIT"], self.tree)), "repair")
        gone = checker.check_claim(self.claims["m.g"], self.tree)
        self.assertEqual((gone["status"], checker.policy_action(gone)), ("contradicted", "omit"))

    def test_ambiguous_or_missing_evidence_is_unresolved(self) -> None:
        (self.tree / "m.py").write_text("def f(a):\n    return a\n\n\ndef f(a, b):\n    return b\n\n\nLIMIT = compute()\n", encoding="utf-8")
        self.assertEqual(checker.check_claim(self.claims["m.f"], self.tree)["status"], "unresolved")
        self.assertEqual(checker.check_claim(self.claims["m.LIMIT"], self.tree)["status"], "unresolved")
        (self.tree / "m.py").unlink()
        missing = checker.check_claim(self.claims["m.f"], self.tree)
        self.assertEqual((missing["status"], checker.policy_action(missing)), ("unresolved", "omit"))
        (self.tree / "m.py").write_text("def broken(:\n", encoding="utf-8")
        self.assertEqual(checker.check_claim(self.claims["m.f"], self.tree)["status"], "unresolved")


class AdaptivePolicyTest(unittest.TestCase):
    """The adaptive policy: verify everything, rank what changed by a fitted utility, keep the byte cap."""

    def setUp(self) -> None:
        from prlib import adaptive

        self.adaptive = adaptive
        self.temp = tempfile.TemporaryDirectory()
        self.tree = Path(self.temp.name)
        (self.tree / "m.py").write_text("LIMIT = 5\n\n\ndef f(a, b=1):\n    return a\n\n\ndef g(x):\n    return x\n", encoding="utf-8")
        self.inventory = memory.build_claims(self.tree, "s" * 40)
        self.claims = self.inventory["claims"]
        lines = "\n".join(f"- [{c['claim_id']}] {c['text']}" for c in self.claims)
        text = f"# Repository memory packet\n\nRecorded at revision ssssssssssss. The repository may have changed since.\n\n## 1. docs/memory/m.part01.md\n\nsource: `m.py`\n\n{lines}\n"
        self.packet = {"text": text, "byte_cap": 8000, "documents": [{"covers": "m.py", "stale": True, "claim_ids": [c["claim_id"] for c in self.claims]}]}
        (self.tree / "m.py").write_text("LIMIT = 7\n\n\ndef f(a, c=1):\n    return a\n", encoding="utf-8")

    def tearDown(self) -> None:
        self.temp.cleanup()

    def rows(self, verification: dict) -> list[dict]:
        return [{"bias": 1.0, "names_symbol": float(r["symbol"] == "m.f"), "names_module": 0.0, "names_path": 0.0, "router_selected": 1.0, "embedding_cosine": 0.5, "repairable": float(bool(r.get("repair_text")))} for r in verification["drifted"]]

    def test_whole_memory_is_verified_and_nothing_false_is_shown(self) -> None:
        verification = self.adaptive.verify_memory(self.claims, self.tree)
        self.assertEqual(verification["counts"], {"supported": 0, "contradicted": 3, "unresolved": 0})
        weights = {name: 0.0 for name in self.adaptive.FEATURES} | {"names_symbol": 4.0}
        context = self.adaptive.build_context(self.packet, verification, self.rows(verification), weights, 8000)
        self.assertLessEqual(context["bytes"], 8000)
        self.assertEqual(context["digest"][0]["symbol"], "m.f")  # the claim the task names is ranked first
        self.assertIn("m.f(a, c=1)", context["text"])
        self.assertNotIn("m.f(a, b=1)`\n", context["text"].split("## 1.")[1])  # the stale line is gone from the packet body
        self.assertIn("[omitted; read `m.py`]", context["text"])
        self.assertEqual(len(context["decisions"]), 3)

    def test_byte_cap_holds_when_the_digest_takes_room(self) -> None:
        verification = self.adaptive.verify_memory(self.claims, self.tree)
        weights = {name: 0.0 for name in self.adaptive.FEATURES}
        context = self.adaptive.build_context(self.packet, verification, self.rows(verification), weights, 700)
        self.assertLessEqual(context["bytes"], 700)

    def test_fitted_utility_prefers_the_informative_feature(self) -> None:
        rows, labels = [], []
        for index in range(200):
            named = float(index % 10 == 0)
            rows.append({"bias": 1.0, "names_symbol": named, "names_module": 0.0, "names_path": 0.0, "router_selected": float(index % 2), "embedding_cosine": 0.4, "repairable": 1.0})
            labels.append(int(named and index % 20 == 0))
        weights = self.adaptive.fit_logistic(rows, labels)
        self.assertGreater(weights["names_symbol"], 1.0)
        self.assertGreater(self.adaptive.utility(weights, rows[0]), self.adaptive.utility(weights, rows[1]))


class CaseAdaptiveArmTest(unittest.TestCase):
    """The adaptive arm of the case studies: one stored claim, verified before the session."""

    def setUp(self) -> None:
        import importlib.util

        spec = importlib.util.spec_from_file_location("cases_under_test", CASES)
        self.cases = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.cases)
        self.case = {"s": "a" * 40, "claim": {"claim_id": "x.claim", "statement": "`f` accepts `b`.", "covered_path": "m.py"}}
        self.blind = self.cases.render_packets(self.case, {"t": {"status": "supported"}})["blind"]

    def test_a_contradicted_claim_is_repaired_and_leads_the_note(self) -> None:
        out = self.cases.render_adaptive(self.case, {"t": {"status": "contradicted", "repair": "`f` no longer takes `b`.", "line": 4}}, self.blind)
        self.assertEqual(out["policy_action"], "repair")
        self.assertIn("recorded `f` accepts `b`.; now `f` no longer takes `b`.", out["text"])
        self.assertIn("- [x.claim] `f` no longer takes `b`.  [repaired]", out["text"])
        self.assertNotIn("- [x.claim] `f` accepts `b`.", out["text"])  # the stale line is not left in the note body
        self.assertLess(out["text"].index("## Changes since"), out["text"].index("- [x.claim]"))

    def test_an_unresolved_claim_is_withheld_and_a_supported_one_is_kept(self) -> None:
        out = self.cases.render_adaptive(self.case, {"t": {"status": "unresolved", "repair": None, "line": None}}, self.blind)
        self.assertEqual(out["policy_action"], "omit")
        self.assertIn("- [x.claim] [omitted; read `m.py`]", out["text"])
        kept = self.cases.render_adaptive(self.case, {"t": {"status": "supported", "line": 4}}, self.blind)
        self.assertEqual((kept["policy_action"], kept["digest"]), ("reuse", None))
        self.assertIn("- [x.claim] `f` accepts `b`.", kept["text"])
        self.assertNotIn("## Changes since", kept["text"])


class RoutingRepoTest(unittest.TestCase):
    def test_routing_works_through_an_aliased_temp_path(self) -> None:
        """macOS temp directories are symlinks; the released helper needs a resolved project root."""
        with tempfile.TemporaryDirectory() as temp:
            real = Path(temp) / "real"
            alias = Path(temp) / "alias"
            real.mkdir()
            try:
                if sys.platform == "win32":
                    made = subprocess.run(["cmd", "/c", "mklink", "/J", str(alias), str(real)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0
                else:
                    alias.symlink_to(real, target_is_directory=True)
                    made = True
            except OSError:
                made = False
            if not made:
                self.skipTest("cannot create a directory alias on this host")
            for label, body in (("s", "def f(a):\n    return a\n"), ("t", "def f(a, b=2):\n    return a\n")):
                (alias / label / "pkg").mkdir(parents=True)
                (alias / label / "pkg" / "mod.py").write_text(body, encoding="utf-8")
            inventory = memory.build_claims(alias / "s", "s" * 40)
            documents = memory.build_documents(inventory, 1500)
            routing = memory.build_routing_repo(alias / "routing", alias / "s", alias / "t", documents)
            routed = memory.route(alias / "routing", "f in pkg mod fails", 5)
            self.assertEqual(routing["changed_scope_files"], ["pkg/mod.py"])
            self.assertEqual(len(routed["documents"]), 1)
            self.assertEqual(list(routed["stale_documents"].values()), [["pkg/mod.py"]])

    def test_answering_repeated_git_queries_once_does_not_change_the_router_result(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            base = Path(temp).resolve()
            for label in ("s", "t"):
                (base / label / "pkg").mkdir(parents=True)
                for number in range(6):
                    changed = label == "t" and number % 2 == 0
                    (base / label / "pkg" / f"mod{number}.py").write_text(f"def retry{number}(total{', backoff=1' if changed else ''}):\n    return total\n", encoding="utf-8")
            inventory = memory.build_claims(base / "s", "s" * 40)
            documents = memory.build_documents(inventory, 1500)
            memory.build_routing_repo(base / "routing", base / "s", base / "t", documents)
            helper = memory.load_helper()
            original = helper.diff_since
            calls = []
            helper.diff_since = lambda *args: calls.append(args) or original(*args)
            try:
                plain = memory.route(base / "routing", "retry total backoff in pkg mod0 mod1 fails", 5, memo=False)
                without = len(calls)
                calls.clear()
                fast = memory.route(base / "routing", "retry total backoff in pkg mod0 mod1 fails", 5)
            finally:
                helper.diff_since = original
            self.assertEqual(plain, fast)
            self.assertGreater(len(plain["stale_documents"]), 1)
            self.assertGreater(without, 1, "the released router asks once per document")
            self.assertEqual(len(calls), 1, "with the memo the same question is asked once")
            self.assertIs(helper.diff_since, original, "the helper is left as it was")


class LedgerAndGradingTest(unittest.TestCase):
    def test_trace_truncation_keeps_terminal_counters(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            ledger = util.Ledger(Path(temp) / "ledger.jsonl", {"run_id": "r"})
            for index in range(2000):
                ledger.event("tool_call", observation="x" * 2000, counters={"actions": 1}, index=index)
            totals = ledger.close(status="completed_patch")
            data = (Path(temp) / "ledger.jsonl").read_bytes()
            rows = util.read_jsonl(Path(temp) / "ledger.jsonl")
            self.assertLessEqual(len(data), util.LEDGER_BYTES)
            self.assertTrue(all(len(r.get("observation", "").encode("utf-8")) <= util.EXCERPT_BYTES for r in rows))
            self.assertEqual(rows[-1]["event_type"], "terminal_summary")
            self.assertEqual(rows[-1]["events_total"], 2000)
            self.assertEqual(rows[-1]["counts"]["tool_call"], 2000)
            self.assertTrue(totals["truncated"] and totals["events_truncated"] > 0)

    def test_requests_use_unique_run_ids_and_flag_empty_patches(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            base = Path(temp)
            attempts = []
            for arm, patch in (("source_only", ""), ("static_stale", "diff --git a/x b/x\n"), ("selective_stale", "diff --git a/y b/y\n")):
                path = base / f"{arm}.diff"
                path.write_text(patch, encoding="utf-8")
                attempts.append({"attempt_id": f"inst__{arm}__seed1__a01", "arm": arm, "backend_name": "b", "patch_path": str(path), "patch_sha256": util.sha256_bytes(patch.encode())})
            manifest = {"dataset": {"name": "SWE-bench/SWE-bench_Lite", "split": "test", "revision": "r"}, "evaluator": {"swebench_revision": "v"}}
            request_dir = grading.build_request(manifest, "h" * 64, "inst", "req-1", attempts, True, base / "requests")
            request = util.read_json(request_dir / "request.json")
            self.assertEqual(len({p["run_id"] for p in request["predictions"]}), 3)
            self.assertEqual([p["empty"] for p in request["predictions"]], [True, False, False])
            record = json.loads((request_dir / request["predictions"][1]["file"]).read_text(encoding="utf-8"))
            self.assertEqual(set(record), {"instance_id", "model_name_or_path", "model_patch"})
            with self.assertRaises(util.BenchError):
                grading.build_request(manifest, "h" * 64, "inst", "req-1", attempts, True, base / "requests")

    def test_control_verdict_needs_a_real_failing_test_and_a_resolved_reference(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            results = Path(temp)

            def put(name: str, report: dict | None, **extra) -> None:
                util.write_json(results / name / "outcome.json", {"report": report, **extra})

            put("gold_control", {"patch_successfully_applied": True, "resolved": True})
            put("base_control", {"patch_successfully_applied": True, "resolved": False, "tests_status": {"FAIL_TO_PASS": {"success": [], "failure": ["t::a"]}}}, skip_patch=True)
            self.assertTrue(grading.control_verdict(results)["ok"])
            put("base_control", None, skipped_empty=True)  # a skipped empty prediction proves nothing
            self.assertFalse(grading.control_verdict(results)["ok"])
            put("base_control", {"patch_successfully_applied": True, "resolved": False, "tests_status": {"FAIL_TO_PASS": {"success": ["t::a"], "failure": []}}}, skip_patch=True)
            self.assertFalse(grading.control_verdict(results)["ok"])
            put("attempt", {"patch_successfully_applied": False, "resolved": False})
            self.assertEqual(grading.read_outcome(results, "attempt")["grading_status"], "patch_apply_failed")
            self.assertEqual(grading.read_outcome(results, "never_sent")["grading_status"], "pending")
            # a patch that applies but breaks the test run: the harness flag is False, the run log says it applied
            put("broken", {"patch_successfully_applied": False, "resolved": False}, apply_lines=["INFO - >>>>> Applied Patch:", "INFO - Test runtime: 2.80 seconds"])
            broken = grading.read_outcome(results, "broken")
            self.assertEqual((broken["apply_status"], broken["grading_status"], broken["resolved"]), ("applied", "unresolved", False))
            self.assertIn("no parseable results", broken["grade_note"])


class EndToEndSmokeTest(unittest.TestCase):
    def test_benchmark_smoke_then_offline_case_replay(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            keep = Path(temp) / "smoke"
            result = call(str(BENCH), "smoke", "--backend", "fake", "--keep", str(keep))
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertNotIn("FAIL", result.stdout)
            summaries = [util.read_json(p) for p in sorted((keep / "runs").glob("*/*/*/summary.json"))]
            self.assertEqual(len(summaries), 3)
            self.assertEqual(len({s["attempt_id"] for s in summaries}), 3)
            self.assertEqual(list((keep / "work").glob("*")), [], "solver workspaces must be deleted after each attempt")
            self.assertTrue(all(s["is_live"] is False and s["status"] in runner.TERMINAL for s in summaries))
            self.assertTrue(all(s["patch"]["local_apply_check"]["ok"] for s in summaries))
            source = next(s for s in summaries if s["arm"] == "source_only")
            self.assertIsNone(source["packet"]["initial_sha256"])
            self.assertFalse(list((keep / "runs").glob("*/source_only/*/packet*.md")))
            self.assertEqual(json.loads((keep / "runs" / "fixture__retry-1" / "source_only" / source["attempt_id"] / "implementer.request.json").read_text(encoding="utf-8"))["context_paths"], [])
            # the adapter reuses the pilot trace as a case report, then the case tool replays it offline, twice
            adapter = call(str(EXPERIMENTS / "integration" / "trace_to_case.py"), "--manifest", str(keep / "prepared" / "frozen.json"), "--instance-id", "fixture__retry-1", "--case-id", "PILOT-T", "--out", str(keep / "case_runs"))
            self.assertEqual(adapter.returncode, 0, adapter.stderr)
            digests = []
            for _ in range(2):
                replay = call("-I", str(CASES), "replay", "--case", "PILOT-T", "--runs", str(keep / "case_runs"), "--offline", cwd=CASES.parent)
                self.assertEqual(replay.returncode, 0, replay.stderr)
                digests.append(json.loads(replay.stdout)["sha256"])
            self.assertEqual(digests[0], digests[1])
            report = (keep / "case_runs" / "PILOT-T" / "report.md").read_text(encoding="utf-8")
            self.assertIn("zero agent observations", report)
            self.assertIn("ungraded", report)

    def test_case_study_smoke(self) -> None:
        result = call(str(CASES), "smoke", "--backend", "fake", cwd=CASES.parent)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn("FAIL ", result.stdout)

    def test_one_issue_entry_point_never_starts_a_batch(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            for bad in ("", "*", "pytest-dev__pytest-*", "a,b", "a b", "frozen.json", "all"):
                result = call("-m", "experiments.validate_pipeline", "--instance-id", bad, "--backend-config", "fake", "--out", temp, cwd=ROOT)
                self.assertEqual(result.returncode, 2, bad)
                self.assertIn("BLOCKED", result.stderr)
            preview = call("-m", "experiments.validate_pipeline", "--instance-id", "pytest-dev__pytest-0000", "--backend-config", "fake", "--out", temp, "--preview-only", cwd=ROOT)
            self.assertEqual(preview.returncode, 0, preview.stderr)
            self.assertIn("exactly one", preview.stdout)
            self.assertIn("evaluator controls  : 2", preview.stdout)
            self.assertIn("live solver attempts: 3", preview.stdout)
            fake = call("-m", "experiments.validate_pipeline", "--instance-id", "pytest-dev__pytest-0000", "--backend-config", "fake", "--out", temp, "--stage", "preflight", cwd=ROOT)
            self.assertEqual(fake.returncode, 2)
            self.assertIn("dry run cannot be the acceptance run", fake.stderr)

    def test_batch_runs_are_opt_in(self) -> None:
        import bench

        manifest = {"issues": [{"instance_id": "a", "status": "held_out"}, {"instance_id": "b", "status": "held_out"}]}
        with self.assertRaises(util.BenchError):
            bench.select_issues(manifest, type("Args", (), {"instance_id": None, "batch": False})(), ("held_out",))
        self.assertEqual(len(bench.select_issues(manifest, type("Args", (), {"instance_id": None, "batch": True})(), ("held_out",))), 2)
        with self.assertRaises(util.BenchError):
            bench.one_instance_id("a*")


def report_issue(instance_id: str, static: str, selective: str, controls_ok: bool | None = True, repo: str = "o/r", model: str = "m:1") -> dict:
    """A synthetic report row in the shape report.build writes. Not a result."""

    def arm(outcome: str) -> dict:
        return {"status": "completed_patch", "outcome": outcome, "generation_status": "patch", "is_live": True, "backend": {"model": model, "quantization": "Q4", "parameter_size": "30B"}, "usage": {"input_tokens": 100, "output_tokens": 10}, "solve_ms": 2000, "actions_used": 3, "counters": {"checks": 0}, "attempt_id": f"{instance_id}__x", "apply_status": "applied", "grading_status": outcome, "patch_bytes": 10, "resources": {}, "exploration": {"reads_until_first_relevant_source": None, "handoff_overlap_ratio": None}}

    controls = None if controls_ok is None else {"ok": controls_ok, "base_control": {"ok": controls_ok, "grading_status": "unresolved", "fail_to_pass_failed": ["t"]}, "gold_control": {"ok": controls_ok, "grading_status": "resolved"}}
    return {"instance_id": instance_id, "status": "held_out", "repo": repo, "stratum": "no_named_drift", "s": "s" * 40, "t": "t" * 40, "packet_sha256": "p" * 64, "controls": controls, "arms": {"source_only": arm("unresolved"), "static_stale": arm(static), "selective_stale": arm(selective)}}


def shard_report(index: int, issues: list[dict], limits: dict | None = None) -> dict:
    study = {"dataset": {"name": "d", "split": "test", "revision": "r"}, "limits": limits or {"time_s": 360, "max_actions": 12}, "planner": {}, "checker": {"max_checks": 3}, "packet": {}, "min_age_days": 30, "seed": 1, "evaluator": {"swebench_revision": "v"}, "driver": {"builder": "b"}, "shard": {"index": index, "of": 2, "split": {"of": 2}}}
    return {"manifest_hash": f"{index}" * 64, "generated_at": "now", "study": study, "issues": issues}


class FullRunTest(unittest.TestCase):
    LITE = {"django/django": 114, "sympy/sympy": 77, "matplotlib/matplotlib": 23, "scikit-learn/scikit-learn": 23, "pytest-dev/pytest": 17, "sphinx-doc/sphinx": 16, "astropy/astropy": 6, "psf/requests": 6, "pylint-dev/pylint": 6, "pydata/xarray": 5, "mwaskom/seaborn": 4, "pallets/flask": 3}

    def test_shards_are_disjoint_complete_and_balanced(self) -> None:
        from prlib import dataset, shard

        public = {f"{repo.replace('/', '__')}-{n}": {"repo": repo} for repo, count in self.LITE.items() for n in range(count)}
        order = dataset.candidate_order(public, sorted(self.LITE), 20261119)
        assignment = shard.assign(order["per_repo"], order["repos"], 2)
        halves = [shard.members(order["round_robin"], assignment, index) for index in (1, 2)]
        self.assertEqual([len(h) for h in halves], [150, 150])
        self.assertEqual(sorted(halves[0] + halves[1]), sorted(public))
        for repo, count in self.LITE.items():
            mine = sum(1 for i in halves[0] if public[i]["repo"] == repo)
            self.assertLessEqual(abs(2 * mine - count), 1, repo)
        # any prefix of a half already covers every repository, and a second person computes the same split
        self.assertEqual({public[i]["repo"] for i in halves[0][:12]}, set(self.LITE))
        again = shard.describe(order["round_robin"], shard.assign(order["per_repo"], order["repos"], 2), 2)
        self.assertEqual(again, shard.describe(order["round_robin"], assignment, 2))
        self.assertEqual(shard.parse("2/2"), (2, 2))
        self.assertEqual(shard.parse(None), (1, 1))
        for bad in ("3/2", "0/2", "half", "1/99"):
            with self.assertRaises(util.BenchError):
                shard.parse(bad)

    def test_grading_requests_travel_on_one_branch_and_reports_come_back(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            base = Path(temp)

            def git(cwd: Path, *args: str) -> str:
                return subprocess.run(["git", "-c", "core.autocrlf=false", *args], cwd=cwd, check=True, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout.strip()

            git(base, "init", "-q", "--bare", "-b", "main", "origin.git")
            work = base / "work"
            git(base, "clone", "-q", str(base / "origin.git"), "work")
            for name, value in (("user.email", "t@example.invalid"), ("user.name", "t")):
                git(work, "config", name, value)
            (work / "experiments").mkdir()
            (work / "experiments" / "grader.py").write_text("print('grader')\n", encoding="utf-8")
            git(work, "add", "-A")
            git(work, "commit", "-q", "-m", "pipeline")
            requests = []
            for name in ("req-a", "req-b"):
                (base / "requests" / name / "predictions").mkdir(parents=True)
                (base / "requests" / name / "request.json").write_text(json.dumps({"request_id": name}), encoding="utf-8")
                (base / "requests" / name / "predictions" / "p.jsonl").write_bytes(b"first line\r\nsecond line\n")
                requests.append(base / "requests" / name)
            branch = grading.push_requests(requests, "grading/test-01", "origin", repo=work)
            listed = git(base, "--git-dir", str(base / "origin.git"), "ls-tree", "-r", "--name-only", branch).splitlines()
            self.assertIn("grading/requests/req-b/predictions/p.jsonl", listed)
            self.assertIn("experiments/grader.py", listed)
            sent = subprocess.run(["git", "--git-dir", str(base / "origin.git"), "cat-file", "blob", f"{branch}:grading/requests/req-a/predictions/p.jsonl"], stdout=subprocess.PIPE, check=True).stdout
            self.assertEqual(sent, b"first line\r\nsecond line\n", "request files travel byte for byte")
            self.assertEqual(git(work, "status", "--porcelain"), "", "publishing touches neither the working tree nor the index")
            self.assertEqual(grading.collect(branch, ["req-a", "req-b"], base / "results", "origin", repo=work), [])
            # a grader finishes one request and commits its report to the same branch
            runner_tree = base / "runner"
            git(base, "clone", "-q", "-b", branch, str(base / "origin.git"), "runner")
            for name, value in (("user.email", "g@example.invalid"), ("user.name", "g")):
                git(runner_tree, "config", name, value)
            (runner_tree / "grading" / "results" / "req-a" / "base_control").mkdir(parents=True)
            (runner_tree / "grading" / "results" / "req-a" / "done.json").write_text(json.dumps({"instance_id": "inst"}), encoding="utf-8")
            (runner_tree / "grading" / "results" / "req-a" / "base_control" / "outcome.json").write_text("{}", encoding="utf-8")
            git(runner_tree, "add", "-A")
            git(runner_tree, "commit", "-q", "-m", "reports")
            git(runner_tree, "push", "-q")
            self.assertEqual(grading.collect(branch, ["req-a", "req-b"], base / "results", "origin", repo=work), ["req-a"])
            landed = grading.result_dir(base / "results", "req-a")
            self.assertTrue((landed / "base_control" / "outcome.json").is_file())
            self.assertLessEqual(len(landed.name), 18, "the local folder name stays short for Windows")
            self.assertFalse(grading.result_dir(base / "results", "req-b").exists())
            (base / "results" / "an-older-request-id").mkdir()  # written under the full id by an earlier version
            self.assertEqual(grading.result_dir(base / "results", "an-older-request-id").name, "an-older-request-id")
            (work / "experiments" / "grader.py").write_text("print('edited')\n", encoding="utf-8")
            with self.assertRaises(util.BenchError):
                grading.push_requests(requests, "grading/test-02", "origin", repo=work)

    def test_infrastructure_errors_are_retried_only_when_asked_and_never_hide_a_solver_result(self) -> None:
        from prlib import report

        with tempfile.TemporaryDirectory() as temp:
            runs = Path(temp)
            key = {"manifest_hash": "h", "instance_id": "inst", "arm": "static_stale", "solver_config_hash": "c", "seed": 1}

            def record(number: int, status: str) -> None:
                folder = runs / "inst" / "static_stale" / f"inst__static_stale__seed1__a{number:02d}"
                util.write_json(folder / "state.json", {"attempt_id": folder.name, "key": {**key, "attempt": number}, "status": status})
                util.write_json(folder / "summary.json", {"attempt_id": folder.name, "key": {**key, "attempt": number}, "status": status})

            record(1, "infra_error")
            self.assertEqual(runner.plan_attempt(runs, key), ("inst__static_stale__seed1__a01", 2))
            self.assertEqual(runner.plan_attempt(runs, key, retry_infra=True), (None, 2))
            self.assertEqual(report.primary_attempt(runs, "inst", "static_stale", "h")["status"], "infra_error")
            record(2, "completed_patch")
            self.assertEqual(runner.plan_attempt(runs, key, retry_infra=True), ("inst__static_stale__seed1__a02", 3))
            self.assertEqual(report.primary_attempt(runs, "inst", "static_stale", "h")["attempt_id"], "inst__static_stale__seed1__a02")
            record(3, "completed_empty")  # a later attempt never replaces the first solver result
            self.assertEqual(report.primary_attempt(runs, "inst", "static_stale", "h")["attempt_id"], "inst__static_stale__seed1__a02")

    def test_bare_clones_are_read_even_when_git_refuses_to_discover_them(self) -> None:
        import os
        from unittest import mock

        from prlib import dataset

        with tempfile.TemporaryDirectory() as temp:
            base = Path(temp)
            work = base / "work"
            work.mkdir()

            def git(cwd: Path, *args: str, when: str = "2020-01-01T00:00:00Z") -> str:
                env = {**os.environ, "GIT_AUTHOR_DATE": when, "GIT_COMMITTER_DATE": when}
                return subprocess.run(["git", "-c", "user.email=t@example.invalid", "-c", "user.name=t", *args], cwd=cwd, env=env, check=True, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout.strip()

            git(work, "init", "-q", "-b", "main")
            (work / "a.py").write_bytes(b"x = 1\n")
            git(work, "add", "-A")
            git(work, "commit", "-q", "-m", "old")
            (work / "a.py").write_bytes(b"x = 2\n")
            git(work, "commit", "-q", "-am", "new", when="2020-03-01T00:00:00Z")
            head = git(work, "rev-parse", "HEAD")
            git(base, "clone", "-q", "--bare", str(work), "clone.git")
            strict = {"GIT_CONFIG_COUNT": "1", "GIT_CONFIG_KEY_0": "safe.bareRepository", "GIT_CONFIG_VALUE_0": "explicit"}
            with mock.patch.dict(os.environ, strict):
                refused = subprocess.run(["git", "rev-parse", "HEAD"], cwd=base / "clone.git", stdout=subprocess.PIPE, stderr=subprocess.PIPE)
                if refused.returncode == 0:
                    self.skipTest("this git does not know safe.bareRepository")
                revisions = dataset.resolve_revisions(base / "clone.git", head, 30)
                digest = dataset.export_snapshot(base / "clone.git", head, base / "t.tar")
            self.assertEqual(revisions["t"], head)
            self.assertNotEqual(revisions["s"], head)
            self.assertEqual(len(digest), 64)

    def test_a_shared_workspace_is_reused_only_when_git_confirms_it_is_clean(self) -> None:
        import tarfile

        with tempfile.TemporaryDirectory() as temp:
            base = Path(temp)
            source = base / "src"
            (source / "pkg").mkdir(parents=True)
            (source / "pkg" / "a.py").write_bytes(b"x = 1\n")
            (source / ".gitignore").write_bytes(b"*.log\n")
            with tarfile.open(base / "t.tar", "w") as archive:
                for path in sorted(p for p in source.rglob("*") if p.is_file()):
                    archive.add(path, arcname=path.relative_to(source).as_posix())
            issue = {"instance_id": "inst", "snapshot_t": str(base / "t.tar"), "tree_t_sha256": runner.tree_hash(source)}
            slot = base / "slot"
            workspace, tree, commit, reused = runner.open_workspace(slot, issue, True)
            self.assertFalse(reused)
            # what an arm can leave behind: an edit, a new file, and a file git ignores
            (workspace / "pkg" / "a.py").write_bytes(b"x = 2\n")
            (workspace / "new.py").write_bytes(b"y = 1\n")
            (workspace / "debug.log").write_bytes(b"ignored by git\n")
            again, tree_again, commit_again, reused = runner.open_workspace(slot, issue, True)
            self.assertTrue(reused)
            self.assertEqual((tree_again, commit_again), (tree, commit))
            self.assertEqual(runner.tree_hash(again), issue["tree_t_sha256"], "the next arm starts from the same bytes as a fresh copy")
            self.assertFalse(runner.open_workspace(slot, issue, False)[3], "without the option every workspace is fresh")
            with self.assertRaises(util.BenchError):
                runner.open_workspace(slot, {**issue, "tree_t_sha256": "0" * 64}, True)

    def test_only_issues_with_passed_controls_are_counted(self) -> None:
        from prlib import report

        issues = [report_issue("a", "unresolved", "resolved"), report_issue("b", "resolved", "resolved"), report_issue("c", "unresolved", "resolved", controls_ok=False), report_issue("d", "unresolved", "resolved", controls_ok=None)]
        summary = report.summarise(issues)
        primary = summary["primary_paired_success"]
        self.assertEqual((primary["held_out_issues"], primary["controls_not_established"], primary["complete_pairs"]), (4, 2, 2))
        self.assertEqual((primary["selective_only"], primary["both_resolved"], primary["static_only"]), (1, 1, 0))
        self.assertEqual(summary["arm_totals"]["selective_stale"]["resolved"], 2)
        self.assertEqual(summary["controls_summary"], {"ok": 2, "not_ok": 1, "no_report": 1})
        self.assertIsNone(report.sign_test_p(0, 0))
        self.assertEqual(report.sign_test_p(5, 0), 0.0625)
        self.assertEqual(report.sign_test_p(1, 1), 1.0)

    def test_combine_merges_disjoint_halves_and_says_when_they_differ(self) -> None:
        from prlib import report

        first = shard_report(1, [report_issue("a", "unresolved", "resolved"), report_issue("b", "resolved", "resolved")])
        second = shard_report(2, [report_issue("c", "resolved", "unresolved"), report_issue("d", "unresolved", "unresolved")])
        merged = report.combine([first, second])
        self.assertTrue(merged["comparable"], [c for c in merged["consistency"] if not c["ok"]])
        primary = merged["primary_paired_success"]
        self.assertEqual((primary["complete_pairs"], primary["selective_only"], primary["static_only"], primary["both_resolved"], primary["neither_resolved"]), (4, 1, 1, 1, 1))
        with tempfile.TemporaryDirectory() as temp:
            report.write(merged, Path(temp))
            text = (Path(temp) / "summary.md").read_text(encoding="utf-8")
            self.assertIn("every check passed", text)
            self.assertEqual(len((Path(temp) / "per_issue.csv").read_text(encoding="utf-8").splitlines()), 1 + 4 * 3)
        with self.assertRaises(util.BenchError):
            report.combine([first, shard_report(2, [report_issue("a", "resolved", "resolved")])])
        other_budget = report.combine([first, shard_report(2, second["issues"], limits={"time_s": 900, "max_actions": 12})])
        self.assertFalse(other_budget["comparable"])
        other_model = report.combine([first, shard_report(2, [report_issue("c", "resolved", "resolved", model="other:7b")])])
        self.assertIn("solver model (name / quantization / size)", [c["check"] for c in other_model["consistency"] if not c["ok"]])
        same_half_twice = report.combine([first, shard_report(1, second["issues"])])
        self.assertIn("shards cover the whole split exactly once", [c["check"] for c in same_half_twice["consistency"] if not c["ok"]])


if __name__ == "__main__":
    unittest.main()
