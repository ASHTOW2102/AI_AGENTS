"""Flags serverless functions with zero invocations over the last 90 days, dead deployments that still carry cost, permissions, and attack surface."""
from typing import Any


def audit(function: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if function.get("invocation_count_last_90_days", 0) == 0:
        findings.append({"severity": "low", "issue": "Function has had zero invocations in the last 90 days."})
    return findings
