"""Grade recorded arms as their evaluation images become available locally.

Uses the repository's request format and local grading entry point unchanged
(prlib.grading.build_request / run_local -> experiments/grader/remote_grade.py).
Usage: gradeloop.py ROOT TAG WORKERS ARM [ARM ...]
ROOT holds s1/prepared and s2/prepared (the two halves from `bench.py prepare --shard k/2`) and
todo.txt with one "<half> <instance_id>" line per issue. TAG must be new for every run under ROOT:
request ids are built from it, and a reused tag would read the results of the earlier run.
An issue is graded once all listed arms have a recorded attempt and at least one patch is non-empty;
issues whose arms are all empty need no harness run (the harness does not grade an empty patch).
"""
import json, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
PAIRED = str(Path(__file__).resolve().parents[1] / "paired_runs")
sys.path.insert(0, PAIRED)
import bench
from prlib import grading
from prlib import report as reporting
from prlib.util import now_iso, read_json, write_json

root, tag, workers, arms = Path(sys.argv[1]), sys.argv[2], int(sys.argv[3]), sys.argv[4:]
out_path = root / f"graded.{tag}.jsonl"
done = {json.loads(l)["instance_id"] for l in out_path.read_text().splitlines()} if out_path.is_file() else set()
todo = [l.split() for l in open(root / "todo.txt")]
loaded = {k: bench.load_manifest(str(root / f"s{k}/prepared/frozen.json")) for k in ("1", "2")}


def image_ready(iid: str) -> bool:
    return subprocess.run(["docker", "image", "inspect", "swebench/sweb.eval.x86_64." + iid.replace("__", "_1776_") + ":latest"], capture_output=True).returncode == 0


def grade(k: str, iid: str) -> dict:
    manifest, manifest_hash, paths = loaded[k]
    summaries = {arm: reporting.primary_attempt(paths["runs"], iid, arm, manifest_hash) for arm in arms}
    row = {"instance_id": iid}
    if all(s["patch"]["bytes"] == 0 for s in summaries.values()):
        return {**row, **{arm: "not_graded_empty_patch" for arm in arms}}
    marker = paths["requests"] / f"{iid}.{tag}.json"
    if not marker.is_file():
        request_id = grading.safe_id(f"{iid}-{tag}-{manifest_hash[:8]}").lower()
        grading.build_request(manifest, manifest_hash, iid, request_id, [bench.attempt_entry(s, arm) for arm, s in summaries.items()], False, paths["requests"])
        write_json(marker, {"request_id": request_id, "created_at": now_iso(), "attempts": {arm: s["attempt_id"] for arm, s in summaries.items()}})
    state = read_json(marker)
    out = grading.result_dir(paths["results"], state["request_id"])
    if not (out / "done.json").is_file():
        subprocess.run([sys.executable, "-c", "import sys; sys.path.insert(0, sys.argv[3]); from prlib import grading; from pathlib import Path; grading.run_local(Path(sys.argv[1]), Path(sys.argv[2]))", str(paths["requests"] / state["request_id"]), str(out), PAIRED], capture_output=True)
    return {**row, **{arm: grading.read_outcome(out, attempt)["grading_status"] for arm, attempt in state["attempts"].items()}}


def ready(k: str, iid: str) -> bool:
    manifest, manifest_hash, paths = loaded[k]
    summaries = [reporting.primary_attempt(paths["runs"], iid, arm, manifest_hash) for arm in arms]
    if any(s is None for s in summaries):
        return False
    return all(s["patch"]["bytes"] == 0 for s in summaries) or image_ready(iid)


import os, shutil
LOCKS = Path(os.environ.get("GRADELOOP_LOCKS", root.parent / "locks")); LOCKS.mkdir(exist_ok=True)
# Start-up clean-up (run only when no grader for this root is active): retry infrastructure errors and unfinished requests.
kept = []
for line in (out_path.read_text().splitlines() if out_path.is_file() else []):
    row = json.loads(line)
    if "error" in row or "infra_error" in row.values():
        done.discard(row["instance_id"])
    else:
        kept.append(line)
out_path.write_text("".join(l + "\n" for l in kept))
for k, (manifest, manifest_hash, paths) in loaded.items():
    for marker in paths["requests"].glob(f"*.{tag}.json"):
        iid = marker.name[: -len(f".{tag}.json")]
        if iid not in done:
            shutil.rmtree(grading.result_dir(paths["results"], read_json(marker)["request_id"]), ignore_errors=True)


def lock(iid: str) -> bool:
    """Two runs name their harness containers alike for the same issue, so only one grader may hold an issue."""
    try:
        os.mkdir(LOCKS / iid)
        return True
    except FileExistsError:
        return False


running = set()
with ThreadPoolExecutor(workers) as pool:
    futures = {}
    while len(done) < len(todo):
        for k, iid in todo:
            if iid not in done and iid not in running and ready(k, iid) and lock(iid):
                running.add(iid); futures[pool.submit(grade, k, iid)] = iid
        for future in [f for f in futures if f.done()]:
            iid = futures.pop(future); running.discard(iid); os.rmdir(LOCKS / iid)
            try:
                row = future.result()
            except Exception as exc:  # recorded, not retried silently
                row = {"instance_id": iid, "error": f"{type(exc).__name__}: {str(exc)[:200]}"}
            with open(out_path, "a") as handle:
                handle.write(json.dumps(row) + "\n")
            done.add(iid)
        time.sleep(5)
print("all graded", len(done))
