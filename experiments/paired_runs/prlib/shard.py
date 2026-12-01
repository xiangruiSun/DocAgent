"""Split the pinned candidate list into disjoint shards so several people can run one study.

The split depends only on the dataset revision, the repository list and the seed, so every
person computes the same shards without exchanging files. Ids are dealt to shards in turn,
repository by repository, which keeps each repository evenly divided and the shard sizes
within one of each other.
"""

from __future__ import annotations

from .util import BenchError, sha256_bytes

MAX_SHARDS = 16


def parse(text: str | None) -> tuple[int, int]:
    """'1/2' -> (1, 2). No value means the whole list as a single shard."""
    if not text:
        return 1, 1
    try:
        index, of = (int(part) for part in text.split("/"))
    except ValueError:
        raise BenchError(f"'{text}' is not a shard; write it as K/N, for example 1/2") from None
    if not 1 <= index <= of <= MAX_SHARDS:
        raise BenchError(f"shard {text} is out of range; K must be between 1 and N, and N at most {MAX_SHARDS}")
    return index, of


def assign(per_repo: dict[str, list[str]], repos: list[str], of: int) -> dict[str, int]:
    """Instance id -> shard number (1-based)."""
    assignment: dict[str, int] = {}
    for repo in repos:
        for instance_id in per_repo[repo]:
            assignment[instance_id] = len(assignment) % of + 1
    return assignment


def members(round_robin: list[str], assignment: dict[str, int], index: int) -> list[str]:
    """One shard's ids in round-robin order, so any prefix of the work covers every repository."""
    return [instance_id for instance_id in round_robin if assignment[instance_id] == index]


def describe(round_robin: list[str], assignment: dict[str, int], of: int) -> dict:
    """Sizes and list hashes for every shard. Two people with the same pins print the same hashes."""
    shards = {}
    for index in range(1, of + 1):
        ids = sorted(i for i in round_robin if assignment[i] == index)
        shards[f"{index}/{of}"] = {"issues": len(ids), "ids_sha256": sha256_bytes("\n".join(ids).encode("utf-8"))}
    return {"of": of, "rule": "ids dealt to shards in turn, repository by repository, in the seeded per-repository order", "shards": shards}
