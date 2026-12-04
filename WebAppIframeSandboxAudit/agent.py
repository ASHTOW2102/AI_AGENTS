"""Flags iframes embedding third-party or user-controlled content without a restrictive sandbox attribute, allowing embedded scripts full access to the parent context."""
from typing import Any


def audit(iframe: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if iframe.get("embeds_untrusted_content") and not iframe.get("sandbox_attribute_set"):
        findings.append({"severity": "high", "issue": "Iframe embeds untrusted content with no sandbox attribute set."})
    return findings
