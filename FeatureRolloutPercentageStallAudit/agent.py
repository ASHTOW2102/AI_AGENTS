"""Audit gradual feature rollouts for ones stuck at a partial percentage long past their planned ramp schedule."""
from typing import Any


def audit(rollouts: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for rollout in rollouts:
        name = rollout.get("name", "<unknown>")
        current_pct = rollout.get("current_pct", 0)
        days_since_last_increase = rollout.get("days_since_last_increase", 0)
        target_pct = rollout.get("target_pct", 100)

        if current_pct < target_pct and days_since_last_increase >= 60:
            findings.append({
                "severity": "high",
                "issue": f"Rollout '{name}' has been stuck at {current_pct}% (target {target_pct}%) for {days_since_last_increase}d.",
            })
        elif current_pct < target_pct and days_since_last_increase >= 21:
            findings.append({
                "severity": "medium",
                "issue": f"Rollout '{name}' has not increased from {current_pct}% in {days_since_last_increase}d.",
            })
    return findings
