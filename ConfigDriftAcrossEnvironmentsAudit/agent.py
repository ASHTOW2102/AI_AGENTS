"""Audit configuration for unexplained drift between environments."""
from typing import Any


def audit(config_keys: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for key in config_keys:
        key_name = key.get("key_name", "<unknown>")
        staging_value = key.get("staging_value")
        production_value = key.get("production_value")
        has_documented_reason = key.get("has_documented_reason", False)
        is_security_relevant = key.get("is_security_relevant", False)

        if staging_value != production_value and not has_documented_reason:
            severity = "high" if is_security_relevant else "medium"
            findings.append({
                "severity": severity,
                "issue": f"Config key '{key_name}' differs between staging and production with no documented reason.",
            })
    return findings
