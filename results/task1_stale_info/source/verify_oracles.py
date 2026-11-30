#!/usr/bin/env python3
"""Evaluator-side sanity check of the patch oracles, run before any agent session.

For every patch case it runs the case's oracle command twice with the same
`cases.py` code the experiment uses:

  1. on the clean tree at t           -> must FAIL (the task is not already done)
  2. on t plus a reference edit       -> must PASS (the oracle is satisfiable here)
  3. on t plus the stale-keyword edit -> must FAIL, where one is defined

The reference edits live only in this file. They are never given to an agent.

    python verify_oracles.py --driver <DocAgent>/experiments/case_studies/cases.py --cache <cache> --out oracle_check.json
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent

# (path, old text, new text) applied to the clean tree at t.
EDITS = {
    "S01": {
        "reference": [("src/urllib3/util/retry.py", "Retry.DEFAULT = Retry(3)", "Retry.DEFAULT = Retry(3, allowed_methods=frozenset({'GET', 'HEAD'}))")],
        "stale": [("src/urllib3/util/retry.py", "Retry.DEFAULT = Retry(3)", "Retry.DEFAULT = Retry(3, method_whitelist=frozenset({'GET', 'HEAD'}))")],
    },
    "S03": {
        "reference": [("src/werkzeug/sansio/utils.py", "    for ref in trusted_list:\n        if ref.startswith(\".\"):", "    for ref in trusted_list:\n        if ref == \"*\":\n            return True\n\n        if ref.startswith(\".\"):")],
        "stale": [("src/werkzeug/wsgi.py", "from .sansio.utils import host_is_trusted\n", "from .sansio.utils import host_is_trusted as _host_is_trusted\n\n\ndef host_is_trusted(hostname, trusted_list):\n    return bool(hostname) and (\"*\" in trusted_list or _host_is_trusted(hostname, trusted_list))\n\n")],
    },
}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--driver", required=True)
    parser.add_argument("--cache", required=True)
    parser.add_argument("--out", default=str(HERE / "oracle_check.json"))
    args = parser.parse_args()
    spec = importlib.util.spec_from_file_location("cases_driver", args.driver)
    cases = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cases)
    manifest, _ = cases.load_manifest(HERE / "cases.json")
    results, ok = {}, True
    for case in manifest["cases"]:
        if case["task"]["kind"] != "patch":
            continue
        repo = cases.source_repo(case, Path(args.cache).resolve())
        row = {}
        for label, expect_pass in (("clean_t", False), ("reference", True), ("stale", False)):
            edits = [] if label == "clean_t" else EDITS[case["case_id"]].get(label)
            if edits is None:
                continue
            with tempfile.TemporaryDirectory(prefix="oracle-check-") as temp:
                tree = Path(temp) / "tree"
                cases.export_tree(repo, case["t"], tree)
                for path, old, new in edits:
                    target = tree / path
                    text = target.read_bytes().decode("utf-8")
                    if text.count(old) != 1:
                        raise SystemExit(f"{case['case_id']} {label}: edit anchor occurs {text.count(old)} times in {path}")
                    target.write_bytes(text.replace(old, new).encode("utf-8"))
                done = subprocess.run(cases.expand(case["oracle"]["command"]), cwd=tree, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120)
            passed = done.returncode == case["oracle"].get("expect_exit_code", 0)
            row[label] = {"exit_code": done.returncode, "passed": passed, "expected_pass": expect_pass, "as_expected": passed == expect_pass, "last_line": (done.stdout.strip() or done.stderr.strip()).splitlines()[-1][:200] if (done.stdout.strip() or done.stderr.strip()) else ""}
            ok = ok and passed == expect_pass
            print(f"{case['case_id']} {label:9} exit {done.returncode}  {'as expected' if passed == expect_pass else 'UNEXPECTED'}  | {row[label]['last_line']}")
        results[case["case_id"]] = row
    Path(args.out).write_text(json.dumps({"python": sys.version.split()[0], "all_as_expected": ok, "results": results}, indent=2) + "\n", encoding="utf-8")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
