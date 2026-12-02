"""Task 1 across models: the seven original cases (C01-C04, S01-S03) and the cross-file cases (P01-P07) with their unmodified driver
(experiments/case_studies/cases.py) and unmodified tool-loop backend, same limits (180 s, 8 visible
actions, temperature 0, seeds 20261119/20/21), three arms. Only the model endpoint differs.

    python task1_models.py --docagent . --out OUT [--models KEY ...] [--rounds 3] [--cases C01 ...]
    python task1_models.py --out OUT --summarise-only
"""
import argparse, csv, json, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

SEEDS = (20261119, 20261120, 20261121)
MODELS = {
    "qwen3-14b": {"model": "qwen/qwen3-14b"},
    "qwen3-coder-30b": {"model": "qwen/qwen3-coder-30b-a3b-instruct", "extra_body": {"provider": {"order": ["Amazon Bedrock"], "allow_fallbacks": False}}},
    "deepseek-v4.1-flash": {"model": "deepseek/deepseek-v4.1-flash"},
    "gpt-5-mini": {"model": "openai/gpt-5-mini"},
    "claude-haiku-5.5": {"model": "anthropic/claude-haiku-5.5"},
    "claude-sonnet-5.5": {"model": "anthropic/claude-sonnet-5.5"},  # refused for this account (provider terms, HTTP 403); not run
    "qwen3.8-max": {"model": "qwen/qwen3.8-max-0902"},
    "grok-4.7": {"model": "x-ai/grok-4.7"},
    "qwen4-max": {"model": "qwen/qwen4-max"},
    "deepseek-v4-pro": {"model": "deepseek/deepseek-v4-pro-0813"},
    "qwen3.5-9b": {"model": "qwen/qwen3.5-9b"},
    "ministral-8b": {"model": "mistralai/ministral-8b-2512"},
    "llama-3.1-8b": {"model": "meta-llama/llama-3.1-8b-instruct"},
}
MANIFESTS = {"C": "results/task1/source/docagent_task1_runpod/cases.json", "S": "results/task1_stale_info/source/cases.json", "P": "results/task1_generalization/cross_file_cases/cases.json"}


def run_model(key, args):
    docagent, out = Path(args.docagent), Path(args.out) / key
    driver = docagent / "experiments/case_studies" / args.driver
    for number in range(1, args.rounds + 1):
        seed = SEEDS[number - 1]
        config = out / "configs" / f"backend_{seed}.json"
        config.parent.mkdir(parents=True, exist_ok=True)
        config.write_text(json.dumps({"name": f"task1-{key}-seed-{seed}", "command": ["{python}", "{experiments}/backends/toolloop_agent.py"],
                                      "settings": {"api_style": "openai", "base_url": "https://openrouter.ai/api/v1", "api_key_env": "OPENROUTER_API_KEY", "temperature": 0, "seed": seed, "location": "hosted (OpenRouter)", "quantization": None, **MODELS[key]}}, indent=2))
        for case in args.cases:
            round_dir = out / f"round_{number:02d}"
            if list((round_dir / case / "attempts").glob("*/summary.json")).__len__() >= (3 if args.arm == "all" else 1):
                continue
            log = out / "logs" / f"r{number}_{case}.log"
            log.parent.mkdir(parents=True, exist_ok=True)
            argv = [sys.executable, str(driver), "run", "--case", case, "--arm", args.arm, "--backend-config", str(config), "--manifest", str(docagent / MANIFESTS[case[0]]), "--cache", str(Path(args.cache) / key),  # one clone cache per model: parallel runs must not share a clone in progress
                     "--out", str(round_dir), "--time-s", "180", "--max-actions", str(args.max_actions)]
            started = time.monotonic()
            done = subprocess.run(argv, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            log.write_text("$ " + " ".join(argv) + "\n" + done.stdout + f"\n[exit {done.returncode} in {time.monotonic() - started:.1f}s]\n")
            print(key, number, case, "exit", done.returncode, f"{time.monotonic() - started:.0f}s", flush=True)


def summarise(out):
    rows = []
    for path in sorted(out.glob("*/round_*/*/attempts/*/summary.json")):
        item = json.loads(path.read_text())
        key, rnd, case = path.parts[-6], path.parts[-5], path.parts[-4]
        usage = item.get("usage") or {}
        ledger = path.with_name("ledger.jsonl")
        text = ledger.read_text() if ledger.exists() else ""
        rows.append({"model": key, "round": rnd, "case": case, "arm": item["arm"], "status": item["status"], "exit_reason": item.get("exit_reason"), "oracle": item["oracle"]["verdict"], "actions": item.get("actions"), "input_tokens": usage.get("input_tokens"), "output_tokens": usage.get("output_tokens"), "check_action": (item.get("check") or {}).get("policy_action"), "text_tool_call_leak": "<function=" in text or "<tool_call>" in text})
    if rows:
        with open(out / "sessions.csv", "w", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(rows[0])); writer.writeheader(); writer.writerows(rows)
    print(len(rows), "sessions")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--docagent"); p.add_argument("--out", required=True); p.add_argument("--cache", default="/workspace/gen/cache")
    p.add_argument("--models", nargs="*", default=list(MODELS)); p.add_argument("--rounds", type=int, default=3)
    p.add_argument("--arm", default="all"); p.add_argument("--max-actions", type=int, default=8); p.add_argument("--driver", default="cases.py")
    p.add_argument("--cases", nargs="*", default=["C01", "C02", "C03", "C04", "S01", "S02", "S03"]); p.add_argument("--summarise-only", action="store_true")
    a = p.parse_args()
    if not a.summarise_only:
        with ThreadPoolExecutor(len(a.models)) as pool:
            list(pool.map(lambda k: run_model(k, a), a.models))
    summarise(Path(a.out))
