#!/usr/bin/env python3
"""Run the stale-information cases in seeded rounds, with all three arms, and summarise.

Uses the unmodified upstream driver (`experiments/case_studies/cases.py`), the
same model settings and limits as Task 1 (qwen3:8b through Ollama, temperature
0, 180 s and 8 visible actions per session), and the same three round seeds.
Nothing is filled in for a missing session.

    python run_rounds.py --driver <DocAgent>/experiments/case_studies/cases.py --cache <cache> --out ../results
    python run_rounds.py --summarise-only --out ../results
"""

from __future__ import annotations

import argparse
import csv
import json
import subprocess
import sys
import time
import urllib.request
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
SEEDS = (20261119, 20261120, 20261121)
ARMS = ("source_only", "blind", "checked")
MODEL = "qwen3:8b"
BASE_URL = "http://127.0.0.1:11434"


def backend(seed: int) -> dict:
    return {"name": f"stale-track-seed-{seed}", "command": ["{python}", "{experiments}/backends/toolloop_agent.py"],
            "settings": {"api_style": "ollama", "base_url": BASE_URL, "model": MODEL, "api_key_env": None, "temperature": 0, "seed": seed, "num_ctx": 16384, "think": False, "location": "local", "quantization": None}}


def call(argv: list[str], log: Path) -> int:
    started = time.monotonic()
    done = subprocess.run(argv, text=True, encoding="utf-8", errors="replace", stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    log.parent.mkdir(parents=True, exist_ok=True)
    log.write_text("$ " + " ".join(argv) + "\n" + done.stdout + f"\n[exit {done.returncode} in {time.monotonic() - started:.1f}s]\n", encoding="utf-8")
    print(f"exit {done.returncode} in {time.monotonic() - started:6.1f}s  {log.name}", flush=True)
    return done.returncode


def summarise(out: Path, case_ids: list[str]) -> dict:
    sessions, trios = [], []
    for round_dir in sorted(out.glob("round_*")):
        number = int(round_dir.name.split("_")[1])
        for case_id in case_ids:
            arms = {}
            for path in sorted((round_dir / case_id / "attempts").glob("*/summary.json")):
                item = json.loads(path.read_text(encoding="utf-8"))
                arms[item["arm"]] = item
                usage = item.get("usage") or {}
                sessions.append({"round": number, "case": case_id, "arm": item["arm"], "attempt_id": item["attempt_id"], "live": item["is_live"], "model": item["backend"].get("model"), "status": item["status"], "exit_reason": item.get("exit_reason"), "oracle": item["oracle"]["verdict"], "passed": item["oracle"]["verdict"] == "pass", "actions": item.get("actions"), "wall_ms": item["timing"]["wall_ms"], "input_tokens": usage.get("input_tokens"), "output_tokens": usage.get("output_tokens"), "initial_hash": item.get("packet_initial_sha256"), "check_status": (item.get("check") or {}).get("status"), "check_action": (item.get("check") or {}).get("policy_action"), "patch_bytes": item.get("patch_bytes"), "order": item.get("order")})
            if arms:
                verdict = {arm: (arms[arm]["oracle"]["verdict"] if arm in arms else "missing") for arm in ARMS}
                matched = "blind" in arms and "checked" in arms and arms["blind"]["packet_initial_sha256"] == arms["checked"]["packet_initial_sha256"] is not None
                if "missing" in (verdict["blind"], verdict["checked"]):
                    pair = "incomplete"
                elif verdict["blind"] == verdict["checked"]:
                    pair = "both_pass" if verdict["blind"] == "pass" else "both_fail"
                else:
                    pair = "improved" if verdict["checked"] == "pass" else "regressed"
                trios.append({"round": number, "case": case_id, **verdict, "pair_outcome": pair, "hashes_match": matched, "control_has_no_note": CONTROL_OK(arms)})
    stability = out / "stability"
    stability.mkdir(parents=True, exist_ok=True)
    for name, rows in (("sessions.csv", sessions), ("trios.csv", trios)):
        if rows:
            with open(stability / name, "w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
                writer.writeheader()
                writer.writerows(rows)
    lines = ["# Stale-information track: repeated evaluations", "", f"Cases {', '.join(case_ids)}; arms source_only, blind, checked; model {MODEL}; temperature 0; round seeds {', '.join(map(str, SEEDS))}.", "",
             "| Case | Source only pass / live | Blind pass / live | Checked pass / live | Blind vs checked |", "|---|---|---|---|---|"]
    rates = {}
    for case_id in case_ids:
        cells = []
        for arm in ARMS:
            rows = [s for s in sessions if s["case"] == case_id and s["arm"] == arm and s["live"]]
            rates[(case_id, arm)] = (sum(s["passed"] for s in rows), len(rows))
            cells.append(f"{rates[(case_id, arm)][0]}/{rates[(case_id, arm)][1]}")
        outcomes = Counter(t["pair_outcome"] for t in trios if t["case"] == case_id)
        lines.append(f"| {case_id} | {cells[0]} | {cells[1]} | {cells[2]} | {dict(sorted(outcomes.items()))} |")
    live = sum(1 for s in sessions if s["live"])
    expected = len(case_ids) * len(ARMS) * len(list(out.glob("round_*")))
    lines += ["", "## Completeness", "", f"Live sessions: {live}/{expected}.", f"Blind/checked pairs starting from identical note bytes: {sum(t['hashes_match'] for t in trios)}/{len(trios)}.",
              f"Source-only sessions that received no note: {sum(t['control_has_no_note'] for t in trios)}/{len(trios)}.", "No missing session was filled with synthetic data.", "",
              "Temperature is 0, so rounds can produce identical outputs despite different seeds; they are not independent samples.", ""]
    (stability / "stability.md").write_text("\n".join(lines), encoding="utf-8")
    result = {"sessions": len(sessions), "live": live, "expected": expected, "rates": {f"{c}:{a}": v for (c, a), v in rates.items()}, "pair_outcomes": dict(Counter(t["pair_outcome"] for t in trios))}
    (stability / "stability.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    return result


def CONTROL_OK(arms: dict) -> bool:
    control = arms.get("source_only")
    return bool(control) and control.get("packet_initial_sha256") is None


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--driver")
    parser.add_argument("--cache")
    parser.add_argument("--out", required=True)
    parser.add_argument("--rounds", type=int, default=3)
    parser.add_argument("--summarise-only", action="store_true")
    args = parser.parse_args()
    out = Path(args.out).resolve()
    manifest = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
    case_ids = [case["case_id"] for case in manifest["cases"]]
    if not args.summarise_only:
        with urllib.request.urlopen(BASE_URL + "/api/version", timeout=10) as response:
            version = json.loads(response.read().decode("utf-8"))
        request = urllib.request.Request(BASE_URL + "/api/generate", data=json.dumps({"model": MODEL, "prompt": "ok", "stream": False, "options": {"num_predict": 1, "num_ctx": 16384}}).encode("utf-8"), headers={"Content-Type": "application/json"})
        urllib.request.urlopen(request, timeout=600).read()  # load the model once so the first session is not charged for it
        info = {"started_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "ollama": version, "model": MODEL, "seeds": list(SEEDS[: args.rounds]), "driver": args.driver, "driver_commit": subprocess.run(["git", "-C", str(Path(args.driver).parent), "rev-parse", "HEAD"], text=True, stdout=subprocess.PIPE).stdout.strip(), "limits": {"time_s": 180, "max_actions": 8}, "python": sys.version.split()[0], "steps": []}
        for number in range(1, args.rounds + 1):
            seed = SEEDS[number - 1]
            round_dir = out / f"round_{number:02d}"
            if round_dir.exists():
                raise SystemExit(f"{round_dir} already exists; earlier attempts are never overwritten")
            config = out / "configs" / f"backend_{seed}.json"
            config.parent.mkdir(parents=True, exist_ok=True)
            config.write_text(json.dumps(backend(seed), indent=2) + "\n", encoding="utf-8")
            for case_id in case_ids:
                code = call([sys.executable, args.driver, "run", "--case", case_id, "--arm", "all", "--backend-config", str(config), "--manifest", str(HERE / "cases.json"), "--cache", args.cache, "--out", str(round_dir), "--time-s", "180", "--max-actions", "8"], out / "logs" / f"r{number}_{case_id}.log")
                info["steps"].append({"stage": f"r{number}_{case_id}", "returncode": code})
            code = call([sys.executable, args.driver, "report", "--runs", str(round_dir), "--out", str(round_dir / "reports")], out / "logs" / f"report_r{number}.log")
            info["steps"].append({"stage": f"report_r{number}", "returncode": code})
        info["finished_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        (out / "batch_status.json").write_text(json.dumps(info, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summarise(out, case_ids), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
