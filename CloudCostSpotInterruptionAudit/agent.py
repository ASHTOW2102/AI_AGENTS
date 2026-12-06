"""Flags workloads running on spot/preemptible instances with no interruption handler registered, losing in-flight work when the instance is reclaimed."""
from typing import Any


def audit(workload: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if workload.get("runs_on_spot_instances") and not workload.get("interruption_handler_registered"):
        findings.append({"severity": "medium", "issue": "Workload runs on spot instances with no interruption handler registered."})
    return findings
