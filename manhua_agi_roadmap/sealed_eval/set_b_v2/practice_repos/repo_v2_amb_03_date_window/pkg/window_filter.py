from datetime import datetime
def filter_by_date(items: list[str], start: str, end: str) -> list[str]:
    s = datetime.fromisoformat(start)
    e = datetime.fromisoformat(end)
    return [x for x in items if s <= datetime.fromisoformat(x) <= e]
