"""Audit internal API gateways for rate-limit bypass rules keyed on a client-supplied header."""
from typing import Any


def audit(gateways: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for gw in gateways:
        name = gw.get("name", "<unknown>")
        bypass_keyed_on_client_header = gw.get("bypass_keyed_on_client_header", False)
        header_value_is_verified = gw.get("header_value_is_verified", False)
        is_internet_facing = gw.get("is_internet_facing", False)

        if bypass_keyed_on_client_header and not header_value_is_verified and is_internet_facing:
            findings.append({
                "severity": "high",
                "issue": f"Gateway '{name}' is internet-facing and bypasses rate limits based on an unverified client-supplied header.",
            })
        elif bypass_keyed_on_client_header and not header_value_is_verified:
            findings.append({
                "severity": "medium",
                "issue": f"Gateway '{name}' bypasses rate limits based on an unverified client-supplied header.",
            })
    return findings
