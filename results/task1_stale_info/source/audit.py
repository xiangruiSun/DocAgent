#!/usr/bin/env python3
"""Supplemental evidence for the stale-information cases. Not a rerun of any agent session.

  * released helper's file-level signal for s..t, per case (recorded apart from the original run records)
  * offline replay of every round-1 case report, compared byte for byte with the saved report
  * per-arm measures read from the saved session files

    python audit.py --driver <DocAgent>/experiments/case_studies/cases.py --cache <cache> --results ../results
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARMS = ("source_only", "blind", "checked")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--driver", required=True)
    parser.add_argument("--cache", required=True)
    parser.add_argument("--results", required=True)
    args = parser.parse_args()
    results = Path(args.results).resolve()
    out = results / "source_audit"
    out.mkdir(parents=True, exist_ok=True)
    spec = importlib.util.spec_from_file_location("cases_driver", args.driver)
    cases = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cases)
    manifest, _ = cases.load_manifest(HERE / "cases.json")
    summary = {"name": "Stale-information track: supplemental evidence, not a rerun of agent sessions", "driver_commit": subprocess.run(["git", "-C", str(Path(args.driver).parent), "rev-parse", "HEAD"], text=True, stdout=subprocess.PIPE).stdout.strip(), "driver_worktree_dirty": bool(subprocess.run(["git", "-C", str(Path(args.driver).parent), "status", "--porcelain", "--", "."], text=True, stdout=subprocess.PIPE).stdout.strip()), "gate": {}, "offline_replay": {}, "measures": {}}
    for case in manifest["cases"]:
        case_id = case["case_id"]
        repo = cases.source_repo(case, Path(args.cache).resolve())
        original = json.loads((results / "round_01" / case_id / "case.json").read_text(encoding="utf-8")).get("released_gate", {})
        summary["gate"][case_id] = {"recorded_in_original_run": {k: original.get(k) for k in ("covered_file_changed", "changed_covered_files", "error")}, "supplemental_recheck": cases.released_gate(repo, case)}
        with tempfile.TemporaryDirectory(prefix="replay-") as temp:
            done = subprocess.run([sys.executable, "-I", args.driver, "replay", "--case", case_id, "--runs", str(results / "round_01"), "--offline", "--out", temp], text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            rebuilt = (Path(temp) / f"{case_id}.md").read_bytes() if done.returncode == 0 else b""
        saved = (results / "round_01" / "reports" / f"{case_id}.md").read_bytes()
        summary["offline_replay"][case_id] = {"exit_code": done.returncode, "model_calls": 0, "sha256": hashlib.sha256(rebuilt).hexdigest(), "identical_to_saved_report": rebuilt == saved}
        owner = case["paths"]["t"][0]
        rows = {}
        for arm in ARMS:
            sessions = []
            for round_dir in sorted(results.glob("round_*")):
                for path in sorted((round_dir / case_id / "attempts").glob(f"{case_id}-{arm}-*/summary.json")):
                    item = json.loads(path.read_text(encoding="utf-8"))
                    events = [json.loads(line) for line in (path.parent / "ledger.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
                    edited = sorted({e.get("path") for e in events if e.get("event_type") == "source_edit" and e.get("ok") is not False and e.get("path")})
                    sessions.append({"round": round_dir.name, "oracle": item["oracle"]["verdict"], "actions": item.get("actions"), "input_tokens": (item.get("usage") or {}).get("input_tokens"), "output_tokens": (item.get("usage") or {}).get("output_tokens"), "source_reads": sum(1 for e in events if e.get("event_type") == "source_read"), "edited_paths": edited, "edited_current_owner": owner in edited, "answer": (item.get("final_answer") or "")[:160]})
            rows[arm] = {"passed": sum(s["oracle"] == "pass" for s in sessions), "sessions": len(sessions), "edited_current_owner": sum(s["edited_current_owner"] for s in sessions), "mean_actions": round(sum(s["actions"] or 0 for s in sessions) / len(sessions), 1) if sessions else None, "mean_input_tokens": round(sum(s["input_tokens"] or 0 for s in sessions) / len(sessions)) if sessions else None, "per_round": sessions}
        summary["measures"][case_id] = {"current_owner_path": owner, "task_kind": case["task"]["kind"], "arms": rows}
    (out / "audit_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for case_id, gate in summary["gate"].items():
        print(case_id, "gate original:", gate["recorded_in_original_run"], "| recheck:", {k: gate["supplemental_recheck"].get(k) for k in ("covered_file_changed", "changed_covered_files", "error")})
    for case_id, replay in summary["offline_replay"].items():
        print(case_id, "replay identical:", replay["identical_to_saved_report"], "exit", replay["exit_code"])
    for case_id, data in summary["measures"].items():
        for arm, row in data["arms"].items():
            print(case_id, f"{arm:11}", f"pass {row['passed']}/{row['sessions']}", "| edited current owner", f"{row['edited_current_owner']}/{row['sessions']}", "| mean actions", row["mean_actions"], "| mean input tokens", row["mean_input_tokens"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
