"""Audit deprecated API versions for missing deprecation headers."""
from typing import Any


def audit(api_versions: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for version in api_versions:
        name = version.get("name", "<unknown>")
        is_deprecated = version.get("is_deprecated", False)
        sends_deprecation_header = version.get("sends_deprecation_header", False)
        days_until_sunset = version.get("days_until_sunset")

        if is_deprecated and not sends_deprecation_header and days_until_sunset is not None and days_until_sunset <= 30:
            findings.append({
                "severity": "high",
                "issue": f"API version '{name}' sunsets in {days_until_sunset} days with no deprecation header.",
            })
        elif is_deprecated and not sends_deprecation_header:
            findings.append({
                "severity": "medium",
                "issue": f"Deprecated API version '{name}' sends no deprecation header.",
            })
    return findings
