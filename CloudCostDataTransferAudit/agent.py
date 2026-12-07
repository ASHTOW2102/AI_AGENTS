"""Flags cross-region or cross-AZ data transfer volumes that have exceeded the configured monthly cost threshold, indicating an architecture that could be colocated to cut egress spend."""
from typing import Any


def audit(transfer: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    monthly_cost = transfer.get("monthly_cost_usd", 0)
    threshold = transfer.get("cost_alert_threshold_usd")
    if threshold and monthly_cost > threshold:
        findings.append({"severity": "low", "issue": f"Cross-region/AZ data transfer cost (${monthly_cost}) exceeds the alert threshold (${threshold})."})
    return findings
