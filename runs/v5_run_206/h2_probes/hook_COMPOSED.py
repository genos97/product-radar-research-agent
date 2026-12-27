"""Editable c8 middleware plugin: filters low-signal, Show HN promo, and short rows before clustering."""

NOISE_SUBSTRINGS = ('show hn: i built', 'show hn: we built', 'top 10 tools', 'sign up today')

def filter_mined_rows(rows: list[dict]) -> list[dict]:
    kept = []
    for r in rows:
        q = (r.get('quote') or '').strip()
        ql = q.lower()
        if len(q) < 25:
            continue
        if any(ns in ql for ns in NOISE_SUBSTRINGS):
            continue
        kept.append(r)
    return kept
