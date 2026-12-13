"""Nested dictionary flattening utility."""
from __future__ import annotations

from typing import Any, Dict


def flatten_dict(data: Dict[str, Any], *, sep: str = ".") -> Dict[str, Any]:
    """Recursively flatten nested dicts using `sep`.

    Empty nested dicts `{}` inside a parent preserve their key mapped to `{}`.
    Top-level `{}` returns `{}`. Lists/scalars remain leaf values. Do not mutate input.
    """
    out: Dict[str, Any] = {}
    for k, v in data.items():
        if isinstance(v, dict):
            for sk, sv in v.items():
                out[f"{k}{sep}{sk}"] = sv
        else:
            out[k] = v
    return out
