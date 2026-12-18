"""Audit autoscaling groups for missing scale-down cooldown periods."""
from typing import Any


def audit(autoscalers: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for autoscaler in autoscalers:
        name = autoscaler.get("name", "<unknown>")
        has_scale_down_cooldown = autoscaler.get("has_scale_down_cooldown", False)
        scaling_events_last_hour = autoscaler.get("scaling_events_last_hour", 0)

        if not has_scale_down_cooldown and scaling_events_last_hour >= 10:
            findings.append({
                "severity": "high",
                "issue": f"Autoscaler '{name}' had {scaling_events_last_hour} scaling events in the last hour with no cooldown.",
            })
        elif not has_scale_down_cooldown:
            findings.append({
                "severity": "medium",
                "issue": f"Autoscaler '{name}' has no scale-down cooldown period.",
            })
    return findings
