"""Flags password fields with autocomplete left fully open ('on'), letting the browser cache and offer up the credential on a shared or public computer."""
from typing import Any


def audit(form: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if form.get("field_type") == "password" and form.get("autocomplete_attribute") == "on":
        findings.append({"severity": "medium", "issue": "Password field has autocomplete='on'."})
    return findings
