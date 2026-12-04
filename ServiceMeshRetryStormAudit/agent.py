"""Flags service mesh retry policies with no budget cap, allowing cascading retries across the call graph to amplify load during an outage."""
from typing import Any


def audit(retry_policy: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if retry_policy.get("max_retries", 0) > 0 and not retry_policy.get("retry_budget_enabled"):
        findings.append({"severity": "high", "issue": "Retries are enabled with no retry budget cap, risking cascading retry storms."})
    return findings
