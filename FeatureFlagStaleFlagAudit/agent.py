"""Flags feature flags that have been fully rolled out (100%) for longer than the configured cleanup grace period but still exist in code."""
from typing import Any


def audit(flag: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    days_at_full_rollout = flag.get("days_at_full_rollout", 0)
    max_days = flag.get("max_cleanup_grace_days")
    if flag.get("rollout_percentage") == 100 and max_days and days_at_full_rollout > max_days:
        findings.append({"severity": "low", "issue": "Flag has been fully rolled out past the cleanup grace period and should be removed."})
    return findings
