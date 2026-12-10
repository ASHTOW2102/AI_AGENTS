"""Flags Helm charts shipping default, hardcoded credentials in values.yaml instead of requiring explicit secrets."""
from typing import Any


def audit(chart: dict) -> list[dict[str, str]]:
    findings = []
    defaults = chart.get("default_values", {})
    for key in ("password", "admin_password", "secret_key", "api_key"):
        if key in defaults and defaults[key]:
            findings.append({"severity": "critical", "issue": f"Chart ships a hardcoded default for '{key}' in values.yaml."})
    return findings
