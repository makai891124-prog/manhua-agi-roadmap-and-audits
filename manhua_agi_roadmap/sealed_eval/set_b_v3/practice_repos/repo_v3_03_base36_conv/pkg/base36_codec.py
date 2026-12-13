"""Base-36 integer encoder and decoder."""
from __future__ import annotations

_ALPHABET = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def int_to_base36(n: int) -> str:
    """Encode an integer into uppercase base-36 ('0'-'9', 'A'-'Z').

    Rules:
    - Reject `bool` or non-`int` inputs with `ValueError`.
    - Return `'0'` when `n == 0`.
    - Prefix `'-'` for negative integers (e.g., `-35 -> '-Z'`, `-36 -> '-10'`).
    """
    # BUG: fails on 0, negatives, and bool inputs.
    chars = []
    while n > 0:
        n, rem = divmod(n, 36)
        chars.append(_ALPHABET[rem])
    return "".join(chars)


def base36_to_int(raw: str) -> int:
    """Decode a base-36 string (case-insensitive, optional leading '+'/'-' and outer spaces) to `int`.

    Rules:
    - Reject non-`str`, empty/whitespace-only strings, bare signs (`'+'`/`'-'`), or any character
      outside ASCII `'0'-'9'` / `'A'-'Z'` / `'a'-'z'` after optional leading sign with `ValueError`.
    """
    # BUG: rejects lowercase, spaces, signs, and fails to validate characters.
    val = 0
    for ch in raw:
        val = val * 36 + _ALPHABET.index(ch)
    return val
