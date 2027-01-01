"""Audit admin impersonation sessions for missing audit log entries."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("no_audit_log_entry", False)
        flag_b = item.get("grants_write_access", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Impersonation session '{name}' has no audit log entry and grants write access.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Impersonation session '{name}' has no audit log entry.",
            })
    return findings
