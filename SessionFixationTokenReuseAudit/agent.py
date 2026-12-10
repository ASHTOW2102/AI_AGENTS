"""Flags authentication flows that do not rotate the session token after login, enabling session fixation attacks."""
from typing import Any


def audit(auth_flow: dict) -> list[dict[str, str]]:
    findings = []
    if not auth_flow.get("rotates_session_on_login"):
        findings.append({"severity": "high", "issue": "Session token is not rotated after successful login, enabling fixation attacks."})
    if not auth_flow.get("rotates_session_on_privilege_change"):
        findings.append({"severity": "medium", "issue": "Session token is not rotated on privilege escalation."})
    return findings
