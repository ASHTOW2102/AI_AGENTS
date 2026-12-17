"""Audit TLS endpoints for incomplete certificate chains."""
from typing import Any


def audit(endpoints: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for endpoint in endpoints:
        name = endpoint.get("name", "<unknown>")
        serves_intermediate_chain = endpoint.get("serves_intermediate_chain", True)
        days_to_expiry = endpoint.get("days_to_expiry", 365)

        if not serves_intermediate_chain and days_to_expiry < 30:
            findings.append({
                "severity": "high",
                "issue": f"Endpoint '{name}' serves an incomplete certificate chain and expires in {days_to_expiry} days.",
            })
        elif not serves_intermediate_chain:
            findings.append({
                "severity": "medium",
                "issue": f"Endpoint '{name}' does not serve the full intermediate certificate chain.",
            })
    return findings
