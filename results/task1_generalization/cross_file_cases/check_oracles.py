"""Evaluator-side check: at t, a current-API solution must pass each oracle and a note-API solution must fail."""
import json, subprocess, sys, tempfile
from pathlib import Path
here = Path(__file__).parent
cases = {c["case_id"]: c for c in json.load(open(here / "cases.json"))["cases"]}
sols = json.load(open(here / "solutions.evaluator.json"))
repos = {"django": "/workspace/cache/repos/django__django.git", "sympy": "/workspace/cache/repos/sympy__sympy.git"}
for cid, (path, good, stale) in sols.items():
    c = cases[cid]; repo = repos["sympy" if "sympy" in c["repo"]["url"] else "django"]
    for label, text in (("current", good), ("stale", stale)):
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run(f"git -C {repo} archive {c['t']} | tar -x -C {tmp}", shell=True, check=True)
            with open(Path(tmp) / path, "a") as h: h.write("\n" + text)
            r = subprocess.run([a.replace("{python}", sys.executable) for a in c["oracle"]["command"]], cwd=tmp, capture_output=True, text=True, timeout=120)
            print(cid, label, "exit", r.returncode, (r.stdout or r.stderr).strip().splitlines()[-1][:150])
