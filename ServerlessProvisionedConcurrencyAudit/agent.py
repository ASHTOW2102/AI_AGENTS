"""Flags latency-sensitive serverless functions with no provisioned concurrency, leaving every scale-up event exposed to cold-start latency."""
from typing import Any


def audit(function: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if function.get("is_latency_sensitive") and not function.get("provisioned_concurrency_configured"):
        findings.append({"severity": "medium", "issue": "Latency-sensitive function has no provisioned concurrency configured."})
    return findings
