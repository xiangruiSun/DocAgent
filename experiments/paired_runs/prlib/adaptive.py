"""EXPERIMENTAL adaptive verification policy. Not part of released DocAgent.

The first policy of this study checks the first few suspect claims of the routed packet, in
router order, and charges each check to the solver as an action. This module replaces both
choices:

1. Every claim of the memory is verified against the current tree before the session starts.
   Verification is a static analysis, so it is not charged to the solver's action budget.
2. The claims that no longer hold are ranked by a learned estimate of how useful each one is for
   the task. The estimate is a logistic model over a few task-conditioned features (does the issue
   name the symbol, does it name the file, did the released router select the file, how close is
   the claim to the issue text in embedding space). Its weights are fitted on issues that are not
   the one being solved; nothing in this module reads a reference patch.
3. The context starts with a digest of the highest-ranked changes, each with the old and the
   current fact, followed by the routed packet in which every exposed claim has been verified.
   The whole context stays under the same byte cap as the stale packet.

Everything here reads the memory recorded at s, the solver-visible tree at t and the issue text.
"""

from __future__ import annotations

import json
import math
import re
import time
import urllib.request
from pathlib import Path

from . import checker
from .memory import CLAIM_LINE
from .util import sha256_bytes

ADAPTIVE_VERSION = "adaptive-context-1"
EMBED_MODEL = "bge-m3"
FEATURES = ("bias", "names_symbol", "names_module", "names_path", "router_selected", "embedding_cosine", "repairable")
GENERIC_STEMS = {"__init__", "main", "base", "utils", "util", "core"}
DIGEST_ITEMS = 10
DIGEST_BYTES = 2400
ISSUE_CHARS = 2000
HEADER = "\n## Changes since this memory was recorded\n\nEach line below was verified against the current source before this session. Lines are ordered by estimated relevance to the task.\n\n"
PACKET_NOTE = "\nEvery claim in the routed packet below was verified against the current source: unmarked claims still hold, [repaired] claims were rewritten from the current source, and [omitted] claims could not be confirmed.\n"


# ---- Verification of the whole memory ---------------------------------------------------------

def verify_memory(claims: list[dict], tree: Path) -> dict:
    """Check every claim against the tree at t. Returns the claims that are not supported, with their check results."""
    started = time.monotonic()
    cache: dict = {}
    drifted = []
    counts = {"supported": 0, "contradicted": 0, "unresolved": 0}
    for claim in claims:
        result = checker.check_claim(claim, tree, cache)
        counts[result["status"]] += 1
        if result["status"] != "supported":
            result["policy_action"] = checker.policy_action(result)
            result["kind"] = claim["predicate"]["type"]
            drifted.append(result)
    return {"drifted": drifted, "counts": counts, "claims": len(claims), "files_parsed": len(cache), "verify_ms": int((time.monotonic() - started) * 1000)}


# ---- Task-conditioned features ------------------------------------------------------------------

def issue_terms(issue_text: str) -> set[str]:
    return set(re.findall(r"[A-Za-z_][A-Za-z0-9_]{3,}", issue_text))


def claim_key(result: dict) -> str:
    """The text that stands for a claim in embedding space: its symbol and what was recorded about it."""
    return f"{result['symbol']}: {result['old_text']}"[:400]


def lexical_features(result: dict, issue_text: str, terms: set[str], routed_paths: set[str]) -> dict:
    leaf = result["symbol"].rsplit(".", 1)[-1]
    stem = result["path"].rsplit("/", 1)[-1][:-3]
    module = result["path"][:-3].replace("/", ".")
    return {
        "names_symbol": float(leaf in terms),
        "names_module": float(stem in terms and stem not in GENERIC_STEMS),
        "names_path": float(result["path"] in issue_text or module in issue_text),
        "router_selected": float(result["path"] in routed_paths),
        "repairable": float(bool(result.get("repair_text"))),
    }


def embed(texts: list[str], base_url: str, model: str = EMBED_MODEL, batch: int = 64, timeout: float = 600) -> list[list[float]]:
    """Embeddings from the local model server. Raises if the server does not answer; there is no silent fallback."""
    vectors: list[list[float]] = []
    for start in range(0, len(texts), batch):
        payload = json.dumps({"model": model, "input": texts[start:start + batch]}).encode("utf-8")
        request = urllib.request.Request(base_url.rstrip("/") + "/api/embed", data=payload, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(request, timeout=timeout) as response:
            vectors.extend(json.loads(response.read().decode("utf-8"))["embeddings"])
    return vectors


def cosine(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    norm = math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b))
    return dot / norm if norm else 0.0


def candidate_features(drifted: list[dict], issue_text: str, routed_paths: set[str], base_url: str) -> list[dict]:
    """One feature row per drifted claim. The issue is embedded once and compared with every claim key."""
    if not drifted:
        return []
    terms = issue_terms(issue_text)
    vectors = embed([issue_text[:ISSUE_CHARS]] + [claim_key(result) for result in drifted], base_url)
    rows = []
    for result, vector in zip(drifted, vectors[1:]):
        row = {"bias": 1.0, **lexical_features(result, issue_text, terms, routed_paths), "embedding_cosine": round(cosine(vectors[0], vector), 4)}
        rows.append(row)
    return rows


# ---- Learned utility ----------------------------------------------------------------------------

def utility(weights: dict, row: dict) -> float:
    z = sum(weights[name] * row[name] for name in FEATURES)
    return 1.0 / (1.0 + math.exp(-max(min(z, 30.0), -30.0)))


def fit_logistic(rows: list[dict], labels: list[int], l2: float = 1.0, steps: int = 60) -> dict:
    """Class-balanced logistic regression by Newton steps on the few features above. Standard library only."""
    names = list(FEATURES)
    n = len(rows)
    positives = sum(labels)
    if not n or not positives or positives == n:
        raise ValueError(f"cannot fit: {n} rows with {positives} positives")
    weight_pos, weight_neg = n / (2.0 * positives), n / (2.0 * (n - positives))
    w = [0.0] * len(names)
    x = [[row[name] for name in names] for row in rows]
    for _ in range(steps):
        gradient = [0.0] * len(names)
        hessian = [[0.0] * len(names) for _ in names]
        for features, label in zip(x, labels):
            z = sum(a * b for a, b in zip(w, features))
            p = 1.0 / (1.0 + math.exp(-max(min(z, 30.0), -30.0)))
            c = weight_pos if label else weight_neg
            for i, fi in enumerate(features):
                gradient[i] += c * (p - label) * fi
                for j, fj in enumerate(features):
                    hessian[i][j] += c * p * (1.0 - p) * fi * fj
        for i in range(1, len(names)):  # the bias is not regularised
            gradient[i] += l2 * w[i]
            hessian[i][i] += l2
        step = _solve(hessian, gradient)
        w = [a - b for a, b in zip(w, step)]
        if max(abs(s) for s in step) < 1e-7:
            break
    return {name: round(value, 6) for name, value in zip(names, w)}


def _solve(matrix: list[list[float]], vector: list[float]) -> list[float]:
    """Gaussian elimination with partial pivoting for the small Newton system."""
    size = len(vector)
    a = [row[:] + [vector[i]] for i, row in enumerate(matrix)]
    for col in range(size):
        pivot = max(range(col, size), key=lambda r: abs(a[r][col]))
        if abs(a[pivot][col]) < 1e-12:
            a[pivot][col] = 1e-12
        a[col], a[pivot] = a[pivot], a[col]
        for row in range(col + 1, size):
            factor = a[row][col] / a[col][col]
            for k in range(col, size + 1):
                a[row][k] -= factor * a[col][k]
    solution = [0.0] * size
    for row in range(size - 1, -1, -1):
        solution[row] = (a[row][size] - sum(a[row][k] * solution[k] for k in range(row + 1, size))) / a[row][row]
    return solution


# ---- Context assembly ---------------------------------------------------------------------------

def digest_line(result: dict) -> str:
    where = f" (line {result['line']})" if result.get("line") else ""
    if result.get("repair_text"):
        return f"- `{result['path']}`{where}: recorded {result['old_text']}; now {result['repair_text']}"
    if result["status"] == "contradicted":
        return f"- `{result['path']}`: recorded {result['old_text']}; this is no longer defined there"
    return f"- `{result['path']}`: recorded {result['old_text']}; this could not be confirmed, read the file"


def build_context(packet: dict, verification: dict, rows: list[dict], weights: dict, max_bytes: int) -> dict:
    """Digest of the most useful changes, then the routed packet with every exposed claim verified, under the packet's byte cap."""
    drifted = verification["drifted"]
    scored = sorted(zip(drifted, rows), key=lambda pair: (-utility(weights, pair[1]), pair[0]["claim_id"]))
    head = "\n".join(packet["text"].split("\n")[:3]) + "\n"  # the packet title and its one-line preamble
    digest_cap = min(DIGEST_BYTES, max_bytes - len((head + PACKET_NOTE).encode("utf-8")))
    digest, used = [], len(HEADER.encode("utf-8"))
    for result, row in scored[:DIGEST_ITEMS]:
        line = digest_line(result)
        size = len((line + "\n").encode("utf-8"))
        if used + size > digest_cap:
            continue
        digest.append({"claim_id": result["claim_id"], "path": result["path"], "symbol": result["symbol"], "status": result["status"], "policy_action": result["policy_action"], "utility": round(utility(weights, row), 4), "line": line, "features": row})
        used += size

    by_id = {result["claim_id"]: result for result in drifted}
    exposed = [cid for entry in packet["documents"] for cid in entry["claim_ids"]]
    decisions = []
    lines = []
    for line in packet["text"].split("\n"):
        match = CLAIM_LINE.match(line)
        claim_id = match.group(1) if match else None
        if claim_id in by_id:
            result = by_id[claim_id]
            decisions.append({k: result[k] for k in ("claim_id", "path", "symbol", "status", "policy_action", "old_text", "repair_text")})
            if result["policy_action"] == "repair":
                line = f"- [{claim_id}] {result['repair_text']}  [repaired]"
            else:
                line = f"- [{claim_id}] [omitted; read `{result['path']}`]"
        lines.append(line)

    body_lines = lines[3:]
    digest_text = (HEADER + "\n".join(item["line"] for item in digest) + "\n") if digest else ""
    prefix = head + digest_text + PACKET_NOTE
    budget = max_bytes - len(prefix.encode("utf-8"))
    kept, dropped_claims, size = [], 0, 0
    for line in body_lines:
        cost = len((line + "\n").encode("utf-8"))
        if size + cost > budget:
            dropped_claims += bool(CLAIM_LINE.match(line))
            continue
        kept.append(line)
        size += cost
    text = prefix + "\n".join(kept)
    data = text.encode("utf-8")
    return {
        "text": text, "sha256": sha256_bytes(data), "bytes": len(data), "byte_cap": max_bytes, "version": ADAPTIVE_VERSION,
        "digest": digest, "decisions": decisions, "exposed_claims": len(exposed), "packet_claims_dropped_for_digest": dropped_claims,
        "drifted_claims": len(drifted), "verified_claims": verification["claims"], "verify_ms": verification["verify_ms"], "counts": verification["counts"],
    }
