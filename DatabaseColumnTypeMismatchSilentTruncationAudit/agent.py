"""Audit application-to-database column type mappings for mismatches that silently truncate data on write."""
from typing import Any


def audit(columns: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for col in columns:
        name = col.get("name", "<unknown>")
        app_max_length = col.get("app_max_length", 0)
        db_max_length = col.get("db_max_length", 0)
        db_truncates_silently = col.get("db_truncates_silently", True)

        if db_truncates_silently and db_max_length > 0 and app_max_length > db_max_length:
            findings.append({
                "severity": "high",
                "issue": f"Column '{name}' allows {app_max_length} chars at the app layer but the DB column only holds {db_max_length} and truncates silently.",
            })
        elif db_max_length > 0 and app_max_length > db_max_length:
            findings.append({
                "severity": "medium",
                "issue": f"Column '{name}' allows {app_max_length} chars at the app layer but the DB column only holds {db_max_length}.",
            })
    return findings
