"""Audit CSRF token validation for overly broad scope matching."""
from typing import Any


def audit(forms: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for form in forms:
        name = form.get("name", "<unknown>")
        has_csrf_token = form.get("has_csrf_token", False)
        token_scope = form.get("token_scope", "form")
        is_state_changing = form.get("is_state_changing", True)

        if is_state_changing and not has_csrf_token:
            findings.append({
                "severity": "high",
                "issue": f"State-changing form '{name}' has no CSRF token at all.",
            })
        elif is_state_changing and token_scope == "session_wide":
            findings.append({
                "severity": "medium",
                "issue": f"Form '{name}' validates its CSRF token against a session-wide scope instead of the specific form.",
            })
    return findings
