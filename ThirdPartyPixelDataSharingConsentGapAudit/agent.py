"""Audit marketing/analytics pixels embedded on a site for firing before consent is actually captured."""
from typing import Any


def audit(pixels: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for pixel in pixels:
        name = pixel.get("name", "<unknown>")
        fires_before_consent = pixel.get("fires_before_consent", False)
        shares_pii = pixel.get("shares_pii", False)
        applies_in_regulated_region = pixel.get("applies_in_regulated_region", False)

        if fires_before_consent and shares_pii and applies_in_regulated_region:
            findings.append({
                "severity": "high",
                "issue": f"Pixel '{name}' fires before consent and shares PII in a regulated region.",
            })
        elif fires_before_consent:
            findings.append({
                "severity": "medium",
                "issue": f"Pixel '{name}' fires before consent is captured.",
            })
    return findings
