def deduplicate_names(names: list[str]) -> list[str]:
    out = []
    for n in names:
        if n not in out:
            out.append(n)
    return out
