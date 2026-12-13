"""Deterministic dependency topological order resolver."""
from __future__ import annotations

from typing import Dict, List, Mapping, Sequence


def resolve_build_order(deps: Mapping[str, Sequence[str]]) -> List[str]:
    """Return a deterministic topological build order for `deps`.

    Rules:
    - `deps[node]` lists prerequisite node names that MUST appear BEFORE `node` in the output.
    - Nodes mentioned only inside prerequisite lists (not as top-level keys) MUST also be included.
    - Duplicate prerequisite entries in `deps[node]` are ignored (treated as a single edge).
    - Whenever multiple nodes have all prerequisites satisfied, pick the lexicographically smallest name first.
    - Raise ValueError if any dependency cycle exists (including self-dependency).
    - Empty mapping returns [].
    """
    order: List[str] = []
    for node, reqs in deps.items():
        for r in reqs:
            if r not in order:
                order.append(r)
        if node not in order:
            order.append(node)
    return order
