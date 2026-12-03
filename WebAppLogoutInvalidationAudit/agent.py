"""Flags logout flows that only clear the client-side cookie without invalidating the session server-side, leaving the same session token usable by anyone who captured it before logout."""
from typing import Any


def audit(session: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not session.get("invalidates_server_side_session_on_logout"):
        findings.append({"severity": "high", "issue": "Logout does not invalidate the session server-side."})
    return findings
