"""Editable c8 middleware."""
def filter_mined_rows(rows: list[dict]) -> list[dict]:
    return [r for r in rows if isinstance(r, dict) and len((r.get('quote') or '').strip()) >= 20]
