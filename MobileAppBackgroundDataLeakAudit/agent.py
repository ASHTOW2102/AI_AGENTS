"""Flags mobile apps that leave sensitive data visible in the app-switcher snapshot/thumbnail when backgrounded, instead of blurring or masking the view."""
from typing import Any


def audit(app: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if app.get("displays_sensitive_data") and not app.get("masks_view_on_background"):
        findings.append({"severity": "medium", "issue": "Sensitive data is visible in the app-switcher snapshot when backgrounded."})
    return findings
