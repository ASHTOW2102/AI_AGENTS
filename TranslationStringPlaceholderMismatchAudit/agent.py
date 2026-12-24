"""Audit localization catalogs for translated strings whose placeholder tokens do not match the source string."""
from typing import Any


def audit(entries: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for entry in entries:
        key = entry.get("key", "<unknown>")
        locale = entry.get("locale", "<unknown>")
        source_placeholders = set(entry.get("source_placeholders", []))
        translated_placeholders = set(entry.get("translated_placeholders", []))
        is_user_facing_error = entry.get("is_user_facing_error", False)

        missing = source_placeholders - translated_placeholders
        if missing and is_user_facing_error:
            findings.append({
                "severity": "high",
                "issue": f"Error string '{key}' ({locale}) is missing placeholders {sorted(missing)}, risking a runtime format crash.",
            })
        elif missing:
            findings.append({
                "severity": "medium",
                "issue": f"String '{key}' ({locale}) is missing placeholders {sorted(missing)}.",
            })
    return findings
