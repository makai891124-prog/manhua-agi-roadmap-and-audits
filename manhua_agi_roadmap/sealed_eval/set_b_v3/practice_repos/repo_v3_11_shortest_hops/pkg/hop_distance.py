"""Shortest hop distance in an undirected graph."""
from __future__ import annotations

from typing import Sequence, Tuple


def shortest_hop_count(edges: Sequence[Tuple[str, str]], start: str, target: str) -> int:
    """Return the minimum number of undirected edges (hops) from `start` to `target`.

    Rules:
    - Validate `start` and `target` are non-empty strings, and `edges` is a list/tuple of
      2-element pairs `(u, v)` of non-empty strings (else raise `ValueError`).
    - Return `0` if `start == target` (even if `edges` is empty).
    - Treat each `(u, v)` as undirected (`u <-> v`), ignoring self-loops and duplicate edges safely.
    - Return `-1` if `target` is unreachable from `start`.
    """
    # BUG: treats graph as directed and uses naive DFS that fails on cycles and misses shortest path!
    adj = {}
    for u, v in edges:
        adj.setdefault(u, []).append(v)

    def dfs(node: str) -> int:
        if node == target:
            return 0
        for nxt in adj.get(node, []):
            sub = dfs(nxt)
            if sub >= 0:
                return sub + 1
        return -1

    return dfs(start)
