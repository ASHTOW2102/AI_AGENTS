"""Flags mobile app screens displaying sensitive data (card numbers, SSNs) with no screenshot/screen-recording redaction enabled, leaking data via the OS app switcher or screen capture."""
from typing import Any


def audit(screen: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if screen.get("displays_sensitive_data") and not screen.get("screenshot_redaction_enabled"):
        findings.append({"severity": "medium", "issue": "Screen shows sensitive data with no screenshot/app-switcher redaction enabled."})
    return findings
