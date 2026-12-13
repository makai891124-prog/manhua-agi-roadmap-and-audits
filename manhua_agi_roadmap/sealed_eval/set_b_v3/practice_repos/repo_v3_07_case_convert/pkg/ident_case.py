"""Identifier CamelCase/acronym to snake_case converter."""
from __future__ import annotations


def camel_to_snake(name: str) -> str:
    """Convert CamelCase, PascalCase, or acronym identifiers to `snake_case`.

    Rules:
    - Validate `isinstance(name, str)` and non-empty after stripping whitespace/separators (else raise `ValueError`).
    - Insert `_` between an acronym and a following capitalized word (`HTTPServer` -> `http_server`,
      `parseXMLDoc` -> `parse_xml_doc`).
    - Insert `_` between a lowercase letter or digit and a following uppercase letter (`fooBar` -> `foo_bar`,
      `v2Beta` -> `v2_beta`, `userID` -> `user_id`).
    - Collapse runs of underscores, hyphens, or whitespace into a single `_`, strip leading/trailing `_`,
      and return lowercase. If the final result is empty, raise `ValueError`.
    """
    # BUG: naively inserts `_` before every uppercase letter, splitting acronyms and adding leading `_`.
    out = []
    for ch in name:
        if ch.isupper():
            out.append("_" + ch.lower())
        else:
            out.append(ch)
    return "".join(out)
