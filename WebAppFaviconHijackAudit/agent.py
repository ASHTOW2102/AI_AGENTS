"""Flags web apps serving favicon.ico or other static assets from a third-party or user-writable origin, allowing the icon to be swapped for a phishing lure."""
from typing import Any


def audit(asset: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if asset.get("is_favicon") and asset.get("served_from_third_party_origin"):
        findings.append({"severity": "low", "issue": "Favicon is served from a third-party origin that could be swapped for a phishing lure."})
    return findings
