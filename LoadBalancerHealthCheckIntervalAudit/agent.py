"""Flags load balancer health checks with an interval too long relative to the configured unhealthy threshold, delaying detection of failed backends."""
from typing import Any


def audit(health_check: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    interval = health_check.get("interval_seconds", 0)
    unhealthy_threshold = health_check.get("unhealthy_threshold", 0)
    max_detection_seconds = health_check.get("max_acceptable_detection_seconds")
    if max_detection_seconds and interval * unhealthy_threshold > max_detection_seconds:
        findings.append({"severity": "medium", "issue": "Health check interval and threshold allow failed backends to go undetected too long."})
    return findings
