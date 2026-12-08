"""Flags secrets templating systems that render user-controlled input through the same template engine used to inject secret values, risking template injection that exfiltrates other secrets."""
from typing import Any


def audit(template_config: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if template_config.get("renders_user_controlled_input") and template_config.get("shares_engine_with_secret_injection"):
        findings.append({"severity": "high", "issue": "User-controlled input is rendered through the same engine used for secret injection, risking template injection."})
    return findings
