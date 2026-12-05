"""Flags serverless functions storing secrets directly as plaintext environment variables instead of referencing a secrets manager."""
from typing import Any


def audit(function: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if function.get("env_vars_contain_secret") and not function.get("uses_secrets_manager_reference"):
        findings.append({"severity": "high", "issue": "Function stores a secret directly in plaintext environment variables."})
    return findings
