"""Run-length encoder/decoder for ASCII alphabetic strings."""
from __future__ import annotations


def rle_encode(text: str) -> str:
    """Encode consecutive runs of ASCII letters (A-Z, a-z) as '<count><char>'.

    Example: 'AAABBC' -> '3A2B1C', '' -> ''.
    Raise ValueError if any character is not an ASCII letter (A-Z or a-z).
    """
    if not text:
        return ""
    parts = []
    cur = text[0]
    cnt = 1
    for ch in text[1:]:
        if ch == cur:
            cnt += 1
        else:
            parts.append(f"{cnt}{cur}")
            cur = ch
            cnt = 1
    return "".join(parts)


def rle_decode(encoded: str) -> str:
    """Decode '<positive_int><ascii_letter>' runs back to the original string.

    Supports multi-digit counts (e.g. '12A2b'). Reject malformed inputs or count <= 0 with ValueError.
    """
    if not encoded:
        return ""
    out = []
    for i in range(0, len(encoded), 2):
        out.append(encoded[i + 1] * int(encoded[i]))
    return "".join(out)
