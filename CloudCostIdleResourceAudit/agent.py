"""Flags provisioned compute resources whose utilization has stayed below the configured idle threshold for longer than the grace period, indicating wasted spend."""
from typing import Any


def audit(resource: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    avg_utilization = resource.get("average_utilization_percentage", 100)
    idle_threshold = resource.get("idle_threshold_percentage", 5)
    days_idle = resource.get("days_below_threshold", 0)
    grace_days = resource.get("grace_period_days", 7)
    if avg_utilization < idle_threshold and days_idle > grace_days:
        findings.append({"severity": "low", "issue": f"Resource utilization has been below {idle_threshold}% for {days_idle} days, indicating wasted spend."})
    return findings
