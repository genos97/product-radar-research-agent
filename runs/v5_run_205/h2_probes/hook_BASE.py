"""Editable c8 middleware plugin: filters low-signal/off-lane mined rows before clustering."""

def filter_mined_rows(rows: list[dict]) -> list[dict]:
    kept = []
    for r in rows:
        q = (r.get('quote') or '').strip()
        if len(q) < 25:
            continue
        kept.append(r)
    return kept
