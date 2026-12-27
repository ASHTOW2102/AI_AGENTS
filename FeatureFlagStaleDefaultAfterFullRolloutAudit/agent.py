"""Flags fully-rolled-out feature flags whose code fallback default still reverts to the old path."""

from typing import Any


def audit(flags: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for flag in flags:
        name = flag.get("flag_name", "unknown")
        rollout_percentage = flag.get("rollout_percentage", 0)
        days_at_full_rollout = flag.get("days_at_full_rollout", 0)
        default_matches_old_behavior = flag.get("code_default_matches_old_behavior", False)
        is_critical_path = flag.get("is_critical_path", False)

        if rollout_percentage < 100 or not default_matches_old_behavior:
            continue

        if days_at_full_rollout >= 90 and is_critical_path:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} has been at 100% rollout for {days_at_full_rollout} days on a "
                    "critical path, but its code default still falls back to the old behavior "
                    "if the flag service is unreachable."
                ),
            })
        elif days_at_full_rollout >= 90:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} has been at 100% rollout for {days_at_full_rollout} days, but its "
                    "code default still falls back to the old behavior."
                ),
            })
        elif days_at_full_rollout >= 30:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} has been at 100% rollout for {days_at_full_rollout} days with a "
                    "stale fallback default, worth cleaning up soon."
                ),
            })
    return findings
