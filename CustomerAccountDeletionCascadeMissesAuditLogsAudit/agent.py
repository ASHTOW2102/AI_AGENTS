"""Audit account deletion cascades for excluded audit log tables."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("cascade_excludes_audit_log_table", False)
        flag_b = item.get("deletion_is_legally_mandated", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Deletion job '{name}' cascade excludes the audit log table and the deletion is legally mandated.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Deletion job '{name}' cascade excludes the audit log table.",
            })
    return findings
