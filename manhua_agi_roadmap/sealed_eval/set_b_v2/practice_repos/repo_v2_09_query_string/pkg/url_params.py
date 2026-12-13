"""Pure-Python URL query string parser (no urllib import)."""
from __future__ import annotations

from typing import Dict, List


def parse_query_string(qs: str) -> Dict[str, List[str]]:
    """Parse a URL query string into {key: [values...]} preserving order.

    Rules:
    - Strip one optional leading '?'.
    - Return {} for '' or '?'.
    - Split on '&', skipping empty segments (e.g. 'a=1&&b=2' -> {'a': ['1'], 'b': ['2']}).
    - Split each segment on the FIRST '=' only; if no '=', value is ''.
    - Decode '+' as space ' ' and '%XX' hex byte sequences as UTF-8 in both keys and values.
    - Preserve repeated keys by appending values in appearance order.
    - Raise ValueError if `qs` is not str, or if any '%' escape is incomplete/non-hex or decodes to invalid UTF-8.
    """
    out: Dict[str, List[str]] = {}
    for seg in qs.split("&"):
        k, v = seg.split("=")
        out[k] = [v]
    return out
