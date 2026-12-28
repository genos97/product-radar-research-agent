"""Part 6.9 Reality Throttle & Cadence Planner for Product Radar v9."""

import datetime
import json
from pathlib import Path
import yaml


def check_throttle(base: Path) -> dict:
    settings = yaml.safe_load((base / "config" / "v9_settings.yaml").read_text(encoding="utf-8")) or {}
    th = settings.get("throttle", {})
    no_test_days = int(th.get("no_test_days", 14))
    no_funnel_days = int(th.get("no_funnel_after_test_days", 14))

    funnels = list((base / "human" / "funnel").glob("*.json"))
    tastes = list((base / "human" / "taste").glob("*.yaml"))
    waves_dir = base / "v9" / "waves"
    has_prior_cycle = waves_dir.exists() and any(waves_dir.glob("*_waves.json"))

    reasons = []
    if has_prior_cycle:
        if not tastes and th.get("require_weekly_taste_after_bootstrap", True):
            reasons.append("missing_weekly_owner_taste_yaml")
        if not funnels:
            oldest = min(p.stat().st_mtime for p in waves_dir.glob("*_waves.json"))
            age_days = (datetime.datetime.now().timestamp() - oldest) / 86400.0
            if age_days > no_test_days:
                reasons.append(f"no_test_funnel_within_{no_test_days}_days")

    return {
        "throttled": len(reasons) > 0,
        "reasons": reasons,
        "daily_intake_always_allowed": True,
        "taste_files": len(tastes),
        "funnel_files": len(funnels),
        "no_funnel_after_test_days": no_funnel_days,
    }
