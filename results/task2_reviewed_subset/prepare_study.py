"""Prepare the hand-reviewed issue list as a frozen study for bench.py (180-day gap).

Every setting comes from the study config (study.full.json: 30 actions, 900 s, 3 checks); only the
issue list and min_age_days differ. Uses prlib unchanged.
"""
import argparse, csv, json, sys
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("--docagent", required=True); parser.add_argument("--cache", required=True); parser.add_argument("--out", required=True)
parser.add_argument("--shortlist", required=True); parser.add_argument("--config", required=True)
args = parser.parse_args()
sys.path.insert(0, str(Path(args.docagent) / "experiments" / "paired_runs"))
from prlib import dataset
from prlib import prepare as prep
from prlib.util import write_json, now_iso

rows = list(csv.DictReader(open(args.shortlist)))
cache, out = Path(args.cache).resolve(), Path(args.out).resolve()
out.mkdir(parents=True, exist_ok=True)
study = prep.load_study(Path(args.config))
study.update({"repos": sorted({r["repo"] for r in rows}), "min_age_days": 180, "tier": {"held_out": len(rows)}, "cache_dir": str(cache), "grader_store": str(cache / "grader_store")})
write_json(out / "study.input.json", {k: v for k, v in study.items() if k not in ("cache_dir", "grader_store")})
data = dataset.load_split(study["dataset"]["name"], study["dataset"]["split"], study["dataset"]["revision"], cache, Path(study["grader_store"]))
issues, statuses, log = [], {}, []
for r in rows:
    task = r["task"]
    result = prep.prepare_issue(prep.spec_from_dataset(data["public"][task], study), study, out)
    issues.append(result["issue"]); statuses[task] = "held_out"
    log.append({**result["screening"], "reviewed_relevance": r["relevance"], "decision": "selected as held_out: reviewed shortlist (outdated claim relevant to the fix)"})
    print(task, result["issue"]["age_days"], result["issue"]["exposed_claims"], flush=True)
write_json(out / "screening_log.json", {"generated_at": now_iso(), "selection_rule": "all 300 SWE-bench Lite issues screened at a 180-day gap; issues with an outdated claim in the packet were reviewed by hand against the reference patch on the evaluator side, and kept where the outdated claim concerns the code the fix changes; solver outcomes never consulted", "entries": log})
manifest = prep.freeze(study, issues, statuses, out)
print("frozen", prep.manifest_hash(manifest), len(issues))
