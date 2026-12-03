"""Flags percentage-rollout feature flags with no sticky bucketing, letting the same user flip between variants on every session instead of getting a consistent experience."""
from typing import Any


def audit(flag: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if flag.get("uses_percentage_rollout") and not flag.get("sticky_bucketing_enabled"):
        findings.append({"severity": "medium", "issue": "Percentage rollout has no sticky bucketing; users flip between variants across sessions."})
    return findings
