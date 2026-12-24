"""Audit API client SDK telemetry for a long tail of ancient client versions still in active use."""
from typing import Any


def audit(apis: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for api in apis:
        name = api.get("name", "<unknown>")
        oldest_active_sdk_age_months = api.get("oldest_active_sdk_age_months", 0)
        pct_traffic_on_oldest_sdk = api.get("pct_traffic_on_oldest_sdk", 0)

        if oldest_active_sdk_age_months >= 36 and pct_traffic_on_oldest_sdk >= 5:
            findings.append({
                "severity": "high",
                "issue": f"API '{name}' still serves {pct_traffic_on_oldest_sdk}% of traffic from an SDK released {oldest_active_sdk_age_months} months ago.",
            })
        elif oldest_active_sdk_age_months >= 36:
            findings.append({
                "severity": "medium",
                "issue": f"API '{name}' still has active traffic from an SDK released {oldest_active_sdk_age_months} months ago.",
            })
    return findings
