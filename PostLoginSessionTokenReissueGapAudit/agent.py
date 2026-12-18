"""Audit login flows for session-fixation risk via token reuse."""
from typing import Any


def audit(login_flows: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for flow in login_flows:
        name = flow.get("name", "<unknown>")
        reissues_session_on_login = flow.get("reissues_session_on_login", True)
        allows_anonymous_pre_session = flow.get("allows_anonymous_pre_session", False)

        if not reissues_session_on_login and allows_anonymous_pre_session:
            findings.append({
                "severity": "high",
                "issue": f"Login flow '{name}' keeps the pre-login session token after authentication.",
            })
        elif not reissues_session_on_login:
            findings.append({
                "severity": "medium",
                "issue": f"Login flow '{name}' does not reissue the session token on login.",
            })
    return findings
