"""Audit API keys for permission scope overreach versus actual usage."""
from typing import Any


def audit(api_keys: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for key in api_keys:
        label = key.get("label", "<unknown>")
        granted_scopes = set(key.get("granted_scopes", []))
        used_scopes = set(key.get("used_scopes", []))
        is_admin_scope_granted = "admin" in granted_scopes

        unused = granted_scopes - used_scopes
        if is_admin_scope_granted and "admin" not in used_scopes:
            findings.append({
                "severity": "high",
                "issue": f"API key '{label}' holds unused 'admin' scope.",
            })
        elif unused:
            findings.append({
                "severity": "medium",
                "issue": f"API key '{label}' holds unused scope(s): {', '.join(sorted(unused))}.",
            })
    return findings
