"""Audit mobile app binaries for admin or privileged API keys embedded directly in client code."""
from typing import Any


def audit(apps: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for app in apps:
        name = app.get("name", "<unknown>")
        embedded_key_scope = app.get("embedded_key_scope", "none")
        key_is_obfuscated = app.get("key_is_obfuscated", False)

        if embedded_key_scope == "admin":
            findings.append({
                "severity": "high",
                "issue": f"App '{name}' embeds an admin-scoped API key in client code, extractable regardless of obfuscation.",
            })
        elif embedded_key_scope == "write" and not key_is_obfuscated:
            findings.append({
                "severity": "medium",
                "issue": f"App '{name}' embeds a write-scoped API key in client code with no obfuscation.",
            })
    return findings
