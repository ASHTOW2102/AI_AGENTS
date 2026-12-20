"""Audit IaC remote state backends for missing encryption at rest."""
from typing import Any


def audit(backends: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for backend in backends:
        name = backend.get("name", "<unknown>")
        encrypted_at_rest = backend.get("encrypted_at_rest", False)
        state_contains_secrets = backend.get("state_contains_secrets", False)

        if not encrypted_at_rest and state_contains_secrets:
            findings.append({
                "severity": "high",
                "issue": f"Backend '{name}' stores state with secrets unencrypted at rest.",
            })
        elif not encrypted_at_rest:
            findings.append({
                "severity": "medium",
                "issue": f"Backend '{name}' stores state unencrypted at rest.",
            })
    return findings
