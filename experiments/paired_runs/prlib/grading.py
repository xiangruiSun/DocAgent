"""Official grading: request bundles for the SWE-bench harness and import of its reports.

This module never grades anything itself. It writes a request (controls and/or
predictions in the official JSONL format), hands it to a grader that runs the
official harness (`experiments/grader/remote_grade.py`, locally with Docker or
on a GitHub-hosted runner), and reads the harness reports back. Reports live
in the grader store, which no solver workspace can reach.
"""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

from .util import EXPERIMENTS_DIR, REPO_ROOT, BenchError, git, now_iso, read_json, run, write_atomic, write_json

BASE_CONTROL = "base_control"
GOLD_CONTROL = "gold_control"


def safe_id(text: str) -> str:
    return "".join(ch if ch.isalnum() or ch in "._-" else "-" for ch in text)


def build_request(manifest: dict, manifest_hash: str, instance_id: str, request_id: str, attempts: list[dict], controls: bool, out_dir: Path) -> Path:
    """Write request.json plus one official predictions file per attempt."""
    request_dir = out_dir / request_id
    if request_dir.exists():
        raise BenchError(f"grading request already exists: {request_dir}")
    predictions = []
    for position, attempt in enumerate(attempts, 1):
        patch = Path(attempt["patch_path"]).read_bytes().decode("utf-8", errors="replace")
        record = {"instance_id": instance_id, "model_name_or_path": safe_id(f"{attempt['backend_name']}__{attempt['arm']}"), "model_patch": patch}
        name = f"predictions/{position:02d}-{safe_id(attempt['arm'])}.jsonl"  # short on purpose: the attempt id is in request.json
        write_atomic(request_dir / name, json.dumps(record, ensure_ascii=False) + "\n")
        predictions.append({"attempt_id": attempt["attempt_id"], "arm": attempt["arm"], "run_id": safe_id(attempt["attempt_id"]).lower(), "file": name, "model_name_or_path": record["model_name_or_path"], "empty": not patch.strip(), "patch_sha256": attempt["patch_sha256"]})
    request = {
        "schema_version": 1, "request_id": request_id, "created_at": now_iso(), "manifest_hash": manifest_hash,
        "dataset_name": manifest["dataset"]["name"], "split": manifest["dataset"]["split"], "dataset_revision": manifest["dataset"]["revision"],
        "swebench_revision": manifest["evaluator"]["swebench_revision"], "instance_id": instance_id, "max_workers": 1,
        "timeout_s": manifest["evaluator"].get("timeout_s", 1800), "controls": [BASE_CONTROL, GOLD_CONTROL] if controls else [], "predictions": predictions,
    }
    write_json(request_dir / "request.json", request)
    return request_dir


def result_dir(results_root: Path, request_id: str) -> Path:
    """Where the reports of one request are kept locally.

    The folder name is a short hash of the request id, because the attempt folders inside it are
    long and Windows stops at 260 characters; the full id is in the folder's done.json. A folder
    written under the full id by an earlier version is still found.
    """
    legacy = results_root / request_id
    return legacy if legacy.is_dir() else results_root / ("r-" + hashlib.sha256(request_id.encode("utf-8")).hexdigest()[:16])


def run_local(request_dir: Path, results_dir: Path) -> None:
    """Run the official harness on this host. Needs Docker and the pinned swebench package."""
    import sys

    if not shutil.which("docker"):
        raise BenchError("local grading needs Docker, which is not on this host; use the remote route")
    run([sys.executable, str(EXPERIMENTS_DIR / "grader" / "remote_grade.py"), "--request", str(request_dir / "request.json"), "--out", str(results_dir)], check=True)


def _git(repo: Path, *args: str, env: dict | None = None, input_text: str | None = None, timeout: float = 600) -> str:
    done = run(["git", *args], cwd=repo, env=env, timeout=timeout, input_text=input_text)
    if done.returncode != 0:
        raise BenchError(f"git {' '.join(args[:2])} failed: {(done.stderr or done.stdout).strip()[-300:]}")
    return done.stdout.strip()


def push_requests(request_dirs: list[Path], branch: str, remote: str = "origin", repo: Path = REPO_ROOT) -> str:
    """Publish grading requests on one branch so the grading workflow picks them up. Explicit opt-in only.

    The branch is the current commit plus `grading/requests/<request id>/...`. It is built with a
    temporary index: nothing is checked out, the working tree is not touched and no long path is
    created. Request files are stored byte for byte.
    """
    if not request_dirs:
        raise BenchError("no grading request to publish")
    if _git(repo, "status", "--porcelain", "--", "experiments", ".github"):
        raise BenchError("commit the pipeline before pushing a grading request: the runner executes the committed grader")
    base = _git(repo, "rev-parse", "HEAD")
    with tempfile.TemporaryDirectory(prefix="grading-index-") as temp:
        env = {**os.environ, "GIT_INDEX_FILE": str(Path(temp) / "index")}
        if run(["git", "config", "--get", "user.email"], cwd=repo).returncode != 0:  # commit-tree needs an identity
            identity = {"NAME": "docagent-bench", "EMAIL": "docagent-bench@users.noreply.github.com"}
            env.update({f"GIT_{role}_{field}": value for role in ("AUTHOR", "COMMITTER") for field, value in identity.items()})
        _git(repo, "read-tree", base, env=env)
        entries = []
        for request_dir in request_dirs:
            for path in sorted(p for p in request_dir.rglob("*") if p.is_file()):
                blob = _git(repo, "hash-object", "-w", "--no-filters", str(path))
                entries.append(f"100644 blob {blob}" + chr(9) + f"grading/requests/{request_dir.name}/{path.relative_to(request_dir).as_posix()}")
        # NUL-terminated on purpose: a text pipe on Windows turns a line feed into CR LF, and git then drops the entry.
        _git(repo, "update-index", "-z", "--add", "--index-info", env=env, input_text="".join(entry + chr(0) for entry in entries))
        tree = _git(repo, "write-tree", env=env)
        staged = set(_git(repo, "ls-tree", "-r", "--name-only", tree, "--", "grading/requests").splitlines())
        missing = [entry.split(chr(9), 1)[1] for entry in entries if entry.split(chr(9), 1)[1] not in staged]
        if missing:
            raise BenchError(f"{len(missing)} request files were not staged, for example {missing[0]}")
        commit = _git(repo, "commit-tree", tree, "-p", base, "-m", f"Grading requests: {len(request_dirs)} on {branch}", env=env)
        _git(repo, "push", "-q", remote, f"{commit}:refs/heads/{branch}")
    return branch


def push_request(request_dir: Path, remote: str = "origin") -> str:
    """Publish one request on its own branch."""
    return push_requests([request_dir], f"grading/{request_dir.name}", remote)


def collect(branch: str, request_ids: list[str], results_root: Path, remote: str = "origin", repo: Path = REPO_ROOT) -> list[str]:
    """Copy finished reports for these requests from one grading branch. Returns the ids that were finished."""
    ref = f"refs/remotes/{remote}/{branch}"
    if run(["git", "fetch", "-q", remote, f"+refs/heads/{branch}:{ref}"], cwd=repo, timeout=600).returncode != 0:
        return []
    blobs: dict[str, dict[str, str]] = {}
    for row in run(["git", "ls-tree", "-r", ref, "--", "grading/results"], cwd=repo).stdout.splitlines():
        meta, _, name = row.partition(chr(9))
        request_id, _, rest = name[len("grading/results/"):].partition("/")
        blobs.setdefault(request_id, {})[rest] = meta.split()[2]
    finished = []
    for request_id in request_ids:
        files = blobs.get(request_id) or {}
        if "done.json" not in files:
            continue
        # Read by object id: a ref:path form can fail on long names. Everything is read before anything is
        # written, and done.json is written last, so a partial copy is never mistaken for a finished one.
        data = {rest: subprocess.run(["git", "cat-file", "blob", oid], cwd=repo, stdout=subprocess.PIPE, check=True).stdout for rest, oid in files.items()}
        target = result_dir(results_root, request_id)
        for rest in sorted(data, key=lambda item: item == "done.json"):
            write_atomic(target / rest, data[rest])
        finished.append(request_id)
    return finished


def fetch_results(request_id: str, results_root: Path, remote: str = "origin", wait_s: float = 0, poll_s: float = 30, branch: str | None = None) -> Path | None:
    """Copy the official reports from the grading branch into the grader store. Returns None while pending."""
    deadline = time.monotonic() + wait_s
    while True:
        if collect(branch or f"grading/{request_id}", [request_id], results_root, remote):
            return result_dir(results_root, request_id)
        if time.monotonic() >= deadline:
            return None
        time.sleep(poll_s)


def read_outcome(results_dir: Path, name: str) -> dict:
    """Normalise one harness result (a control or an attempt) into separate apply and grade statuses."""
    path = results_dir / name / "outcome.json"
    if not path.is_file():
        return {"grading_status": "pending", "resolved": None, "apply_status": "not_run", "report": None}
    outcome = read_json(path)
    report = outcome.get("report") or {}
    if outcome.get("skipped_empty"):
        return {**outcome, "grading_status": "not_graded_empty_patch", "resolved": False, "apply_status": "not_run"}
    if outcome.get("error") or not report:
        return {**outcome, "grading_status": "infra_error", "resolved": None, "apply_status": "unknown"}
    # The harness sets patch_successfully_applied only when it could parse test results, so a patch that
    # applies but breaks the test run shows False there. The apply step itself is read from the run log.
    log = " ".join(outcome.get("apply_lines") or [])
    applied = bool(report.get("patch_successfully_applied")) or bool(outcome.get("skip_patch")) or (">>>>> Applied Patch" in log and "Patch Apply Failed" not in log)
    note = None
    if report.get("infra_failure"):
        status = "infra_error"
    elif not applied:
        status = "patch_apply_failed"
    elif report.get("resolved"):
        status = "resolved"
    else:
        status = "unresolved"
        if not report.get("tests_status"):
            note = "patch applied, but the test run produced no parseable results (the patched code could not be imported or collected); the harness reports resolved=false"
    resolved = report.get("resolved") if status in {"resolved", "unresolved"} else (False if status == "patch_apply_failed" else None)
    return {**outcome, "grading_status": status, "resolved": resolved, "apply_status": "applied" if applied else "failed", "grade_note": note}


def control_verdict(results_dir: Path) -> dict:
    """Environment controls: the unmodified base must fail a FAIL_TO_PASS test; the reference patch must resolve."""
    base = read_outcome(results_dir, BASE_CONTROL)
    gold = read_outcome(results_dir, GOLD_CONTROL)
    tests = ((base.get("report") or {}).get("tests_status") or {}).get("FAIL_TO_PASS") or {}
    base_failed = sorted(tests.get("failure") or [])
    base_ok = base["grading_status"] == "unresolved" and len(base_failed) > 0
    gold_ok = gold["grading_status"] == "resolved"
    return {
        "base_control": {"expected": "at least one FAIL_TO_PASS test runs and fails on the unmodified base", "grading_status": base["grading_status"], "fail_to_pass_failed": base_failed, "fail_to_pass_passed": sorted(tests.get("success") or []), "ok": base_ok},
        "gold_control": {"expected": "official grader marks the reference patch resolved", "grading_status": gold["grading_status"], "ok": gold_ok},
        "ok": base_ok and gold_ok, "environment": (read_json(results_dir / "done.json") if (results_dir / "done.json").is_file() else {}),
    }
