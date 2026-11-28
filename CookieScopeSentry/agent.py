"""Flags session cookies scoped to the parent domain, which sends them to every subdomain and widens the blast radius of an XSS bug on any one of them."""
from typing import Any


def audit(cookie: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if cookie.get("is_session_cookie") and cookie.get("scoped_to_parent_domain"):
        findings.append({"severity": "high", "issue": "Session cookie is scoped to the parent domain, exposing it to every subdomain."})
    return findings
