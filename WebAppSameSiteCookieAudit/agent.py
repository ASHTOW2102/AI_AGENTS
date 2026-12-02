"""Flags session cookies set with SameSite=None, sending them along with every cross-site request and widening CSRF exposure."""
from typing import Any


def audit(cookie: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if cookie.get("is_session_cookie") and cookie.get("samesite_attribute") == "none":
        findings.append({"severity": "high", "issue": "Session cookie is set with SameSite=None."})
    return findings
