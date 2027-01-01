"""Audit data retention deletion jobs that run ahead of backup confirmation."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("deletes_before_backup_confirmed", False)
        flag_b = item.get("no_restore_point_after_deletion", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Retention job '{name}' deletes before backup confirmation and leaves no restore point.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Retention job '{name}' deletes before backup confirmation.",
            })
    return findings
