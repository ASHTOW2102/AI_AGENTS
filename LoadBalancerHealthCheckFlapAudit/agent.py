"""Flags load balancer health checks with thresholds too sensitive, causing backend flapping in and out of rotation."""
from typing import Any


def audit(health_check: dict) -> list[dict[str, str]]:
    findings = []
    if health_check.get("unhealthy_threshold", 2) <= 1:
        findings.append({"severity": "medium", "issue": "Unhealthy threshold of 1 causes a backend to be pulled on a single failed check."})
    interval = health_check.get("interval_seconds", 5)
    timeout = health_check.get("timeout_seconds", 5)
    if timeout >= interval:
        findings.append({"severity": "high", "issue": "Health check timeout is greater than or equal to the check interval."})
    return findings
