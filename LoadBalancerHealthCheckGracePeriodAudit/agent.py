"""Flags load balancers whose health check grace period is shorter than the application's own startup time, causing healthy-but-still-starting instances to be killed."""
from typing import Any


def audit(lb: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    grace_period = lb.get("health_check_grace_period_s", 0)
    startup_time = lb.get("app_startup_time_s", 0)
    if startup_time and grace_period < startup_time:
        findings.append({"severity": "medium", "issue": f"Health check grace period ({grace_period}s) is shorter than app startup time ({startup_time}s)."})
    return findings
