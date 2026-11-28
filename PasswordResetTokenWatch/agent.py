"""Flags password reset tokens with no expiry at all, or whose expiry window exceeds the application's own configured maximum."""
from typing import Any


def audit(reset_flow: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not reset_flow.get("token_has_expiry"):
        findings.append({"severity": "high", "issue": "Password reset token has no expiry."})
    else:
        expires = reset_flow.get("token_expires_minutes", 0)
        max_allowed = reset_flow.get("max_allowed_minutes", 0)
        if max_allowed and expires > max_allowed:
            findings.append({"severity": "medium", "issue": f"Reset token expiry ({expires}m) exceeds the max allowed ({max_allowed}m)."})
    return findings
