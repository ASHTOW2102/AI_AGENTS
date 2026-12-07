"""Flags session cookies scoped to a parent domain (e.g. .example.com) instead of the specific subdomain, letting any subdomain read and forge the session cookie."""
from typing import Any


def audit(cookie: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    domain = cookie.get("domain", "")
    if cookie.get("is_session_cookie") and domain.startswith("."):
        findings.append({"severity": "medium", "issue": f"Session cookie is scoped to parent domain '{domain}', readable by any subdomain."})
    return findings
