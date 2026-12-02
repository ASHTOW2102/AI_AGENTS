"""Flags mobile app screens that display sensitive data without blocking screenshots or screen recording."""
from typing import Any


def audit(app: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if app.get("displays_sensitive_data") and not app.get("blocks_screenshots"):
        findings.append({"severity": "medium", "issue": "Screen displays sensitive data with no screenshot/recording protection."})
    return findings
