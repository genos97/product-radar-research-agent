# Owner Weekly Taste Calibration (`human/taste/<YYYY-Www>.yaml`)

Rate the 3 weekly Track W wave cards and 2 Track B theses (1 to 5) *before* reading any agent scores.

Schema:
```yaml
week: "2026-W52"
ratings:
  - item_id: "WAVE-001"
    rating: 4
    reason: "Clear share loop and real DIY pain"
    seen_claude_verdict: false
```

Note: Entries with `seen_claude_verdict: true` are excluded from automated Harness2 calibration.
