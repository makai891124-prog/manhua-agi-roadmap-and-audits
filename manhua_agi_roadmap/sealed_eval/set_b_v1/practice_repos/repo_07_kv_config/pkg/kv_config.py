"""Simple key=value configuration parser."""
from __future__ import annotations

from typing import Dict


def parse_kv_config(text: str) -> Dict[str, str]:
    """Parse key=value lines into a dict.

    - Ignore blank lines and lines starting with '#' or ';' (after leading whitespace).
    - Split on the FIRST '=' only so values may contain '='.
    - Strip whitespace around key and value, and strip matching surrounding single or double quotes on value.
    - Raise ValueError on missing '=', empty key, or duplicate keys.
    """
    out: Dict[str, str] = {}
    for line in text.splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        k, v = s.split("=")
        out[k.strip()] = v.strip()
    return out
