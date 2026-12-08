"""Flags serverless function alias deployments that shift 100% of traffic to a new version immediately, skipping a gradual canary rollout that would catch regressions early."""
from typing import Any


def audit(deployment: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if deployment.get("traffic_shift_percentage") == 100 and not deployment.get("canary_period_completed"):
        findings.append({"severity": "medium", "issue": "Deployment shifts 100% of traffic immediately, skipping a gradual canary rollout."})
    return findings
