"""Flags web apps storing auth tokens in localStorage/sessionStorage, where they are readable by any script on the page and thus exposed to XSS-based theft."""
from typing import Any


def audit(app: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if app.get("stores_auth_token_in_web_storage"):
        findings.append({"severity": "high", "issue": "Auth token is stored in localStorage/sessionStorage, exposed to theft via XSS."})
    return findings
