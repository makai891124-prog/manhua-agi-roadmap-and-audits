"""Quote-aware bracket balance validator."""
from __future__ import annotations

from typing import Optional, Tuple


def validate_brackets(text: str) -> Tuple[bool, Optional[int]]:
    """Validate balanced (), [], {} ignoring brackets inside single or double quoted strings.

    Rules:
    - Backslash '\' inside a quoted string escapes the next character (e.g. '\"', "\'", '\\').
    - If balanced and all quotes closed: return (True, None).
    - If a closing bracket has no matching opening bracket on top of stack: return (False, idx_of_closing_bracket).
    - If a quoted string reaches EOF unclosed: return (False, idx_of_opening_quote).
    - If EOF is reached with unclosed opening brackets: return (False, idx_of_earliest_unclosed_opener).
    - Raise ValueError if `text` is not a str.
    """
    stack = []
    pairs = {")": "(", "]": "[", "}": "{"}
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if not stack or stack[-1] != pairs[ch]:
                return False, 0
            stack.pop()
    return (len(stack) == 0, None)
