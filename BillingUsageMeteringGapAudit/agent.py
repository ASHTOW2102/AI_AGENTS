"""Audit billable API paths for usage-metering bypass."""
from typing import Any


def audit(endpoints: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for endpoint in endpoints:
        name = endpoint.get("name", "<unknown>")
        is_billable = endpoint.get("is_billable", False)
        always_records_usage = endpoint.get("always_records_usage", True)
        monthly_call_volume = endpoint.get("monthly_call_volume", 0)

        if is_billable and not always_records_usage and monthly_call_volume >= 100000:
            findings.append({
                "severity": "high",
                "issue": f"Billable endpoint '{name}' has a usage-metering gap at {monthly_call_volume} calls/month.",
            })
        elif is_billable and not always_records_usage:
            findings.append({
                "severity": "medium",
                "issue": f"Billable endpoint '{name}' has a usage-metering gap.",
            })
    return findings
