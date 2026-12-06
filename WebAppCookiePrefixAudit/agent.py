"""Flags security-sensitive cookies that omit the __Secure- or __Host- name prefix, losing the browser-enforced guarantees those prefixes provide against scope and downgrade attacks."""
from typing import Any


def audit(cookie: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    name = cookie.get("name", "")
    if cookie.get("is_security_sensitive") and not (name.startswith("__Secure-") or name.startswith("__Host-")):
        findings.append({"severity": "low", "issue": "Security-sensitive cookie does not use the __Secure- or __Host- name prefix."})
    return findings
