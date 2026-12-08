"""Flags Android intent filters for deep links that omit android:autoVerify, allowing another app to register the same URL pattern and intercept the link."""
from typing import Any


def audit(intent_filter: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if intent_filter.get("handles_deep_links") and not intent_filter.get("auto_verify_enabled"):
        findings.append({"severity": "medium", "issue": "Deep link intent filter omits autoVerify, allowing another app to intercept the link."})
    return findings
