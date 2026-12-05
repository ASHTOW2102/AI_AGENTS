"""Flags mobile apps that copy sensitive data to the system clipboard with no expiry, leaving it readable by other apps indefinitely."""
from typing import Any


def audit(clipboard_write: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if clipboard_write.get("contains_sensitive_data") and not clipboard_write.get("expires_after_seconds"):
        findings.append({"severity": "medium", "issue": "Sensitive data copied to clipboard with no expiry set."})
    return findings
