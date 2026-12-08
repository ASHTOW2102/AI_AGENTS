"""Flags window.postMessage listeners that process incoming messages without validating event.origin, allowing any embedded or opened page to inject messages."""
from typing import Any


def audit(listener: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not listener.get("validates_event_origin"):
        findings.append({"severity": "high", "issue": "postMessage listener does not validate event.origin, accepting messages from any page."})
    return findings
