"""Audit admin user-impersonation features for actions taken while impersonating that are not logged under the admin's identity."""
from typing import Any


def audit(sessions: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for session in sessions:
        admin = session.get("admin", "<unknown>")
        logs_admin_identity_while_impersonating = session.get("logs_admin_identity_while_impersonating", False)
        actions_taken = session.get("actions_taken", 0)
        performed_write_action = session.get("performed_write_action", False)

        if not logs_admin_identity_while_impersonating and performed_write_action:
            findings.append({
                "severity": "high",
                "issue": f"Admin '{admin}' performed a write action while impersonating without the admin identity being logged.",
            })
        elif not logs_admin_identity_while_impersonating and actions_taken > 0:
            findings.append({
                "severity": "medium",
                "issue": f"Admin '{admin}' took {actions_taken} action(s) while impersonating without the admin identity being logged.",
            })
    return findings
