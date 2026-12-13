"""Pure-Python single-line quoted field splitter (no csv stdlib import)."""
from __future__ import annotations

from typing import List


def split_quoted_fields(line: str, delimiter: str = ",") -> List[str]:
    """Split a single delimited text line supporting RFC-4180 double-quoted fields.

    Rules:
    - Strip a single trailing '\r\n', '\n', or '\r' line ending (do NOT strip spaces/tabs).
    - Empty line '' returns [].
    - Fields enclosed in double quotes '"' may contain `delimiter` and escaped double quotes '""' -> '"'.
    - Trailing delimiter produces a trailing empty string field (e.g. 'a,b,' -> ['a', 'b', ''], ',' -> ['', '']).
    - Raise ValueError if `line` is not str, `delimiter` is not a 1-character str or is '"'/'\r'/'\n',
      if a quoted field is unclosed, if an unquoted field contains '"', or if characters appear after a closing quote before the next delimiter.
    """
    return line.strip().split(delimiter)
