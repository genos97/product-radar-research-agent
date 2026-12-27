"""Editable c8 middleware plugin: drops Show HN promo, 4-5 star praise, and short stubs."""

NOISE = ('show hn: i built', 'show hn: we built', 'top 10 tools', '(5 stars)', '(4 stars)', 'merchants say')

def filter_mined_rows(rows: list[dict]) -> list[dict]:
    out = []
    for r in rows:
        if not isinstance(r, dict):
            continue
        q = (r.get('quote') or '').strip()
        if len(q) < 28 or any(n in q.lower() for n in NOISE):
            continue
        out.append(r)
    return out
