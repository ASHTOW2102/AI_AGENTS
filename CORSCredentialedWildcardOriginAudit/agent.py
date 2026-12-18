"""Audit CORS configs for wildcard origin combined with credentials."""
from typing import Any


def audit(cors_configs: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for config in cors_configs:
        name = config.get("name", "<unknown>")
        allowed_origin = config.get("allowed_origin", "")
        allows_credentials = config.get("allows_credentials", False)

        if allowed_origin == "*" and allows_credentials:
            findings.append({
                "severity": "high",
                "issue": f"CORS config '{name}' combines a wildcard origin with credentialed requests.",
            })
        elif allowed_origin == "*":
            findings.append({
                "severity": "medium",
                "issue": f"CORS config '{name}' allows any origin.",
            })
    return findings
