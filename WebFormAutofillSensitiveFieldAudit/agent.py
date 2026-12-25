"""Audit web form field configurations for sensitive inputs left open to browser autofill and autocomplete caching."""
from typing import Any


def audit(fields: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for field in fields:
        name = field.get("name", "<unknown>")
        is_sensitive = field.get("is_sensitive", False)
        autocomplete_disabled = field.get("autocomplete_disabled", False)
        is_shared_device_context = field.get("is_shared_device_context", False)

        if is_sensitive and is_shared_device_context and not autocomplete_disabled:
            findings.append({
                "severity": "high",
                "issue": f"Sensitive field '{name}' allows autofill on a form typically used on shared devices.",
            })
        elif is_sensitive and not autocomplete_disabled:
            findings.append({
                "severity": "medium",
                "issue": f"Sensitive field '{name}' allows browser autofill/autocomplete.",
            })
    return findings
