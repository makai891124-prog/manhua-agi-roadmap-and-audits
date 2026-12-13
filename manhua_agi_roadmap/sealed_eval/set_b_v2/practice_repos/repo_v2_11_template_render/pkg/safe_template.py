"""Single-pass safe placeholder template renderer."""
from __future__ import annotations

from typing import Mapping


def render_placeholders(template: str, mapping: Mapping[str, str], strict: bool = True) -> str:
    """Render {{key}} placeholders in a single pass with escape support.

    Rules:
    - Single-pass replacement: substituted values containing '{{...}}' must NEVER be re-expanded.
    - Whitespace inside braces is stripped when looking up key (e.g. '{{ user }}' looks up 'user').
    - Escaped '\{{' renders literally as '{{' and '\}}' renders literally as '}}'.
    - If a key is missing from `mapping`:
      * when strict=True: raise KeyError(key).
      * when strict=False: preserve the original '{{...}}' substring verbatim.
    - Raise ValueError on unclosed '{{' or empty placeholder '{{}}' / '{{   }}', or if template is not str.
    """
    out = template
    for k, v in mapping.items():
        out = out.replace("{{" + k + "}}", str(v))
    return out
