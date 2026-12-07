"""Flags committed-use/savings-plan commitments whose actual utilization ratio has fallen below the configured minimum, indicating the account is paying for unused committed capacity."""
from typing import Any


def audit(commitment: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    utilization_ratio = commitment.get("utilization_ratio", 1.0)
    min_ratio = commitment.get("min_acceptable_utilization_ratio", 0.8)
    if utilization_ratio < min_ratio:
        findings.append({"severity": "low", "issue": f"Commitment utilization ({utilization_ratio}) is below the acceptable minimum ({min_ratio})."})
    return findings
