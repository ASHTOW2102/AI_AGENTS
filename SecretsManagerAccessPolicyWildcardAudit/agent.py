"""Audit secrets-manager access policies for wildcard resource grants that expose unrelated secrets."""
from typing import Any


def audit(policies: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for policy in policies:
        name = policy.get("name", "<unknown>")
        resource_pattern = policy.get("resource_pattern", "")
        grants_write = policy.get("grants_write", False)

        if resource_pattern == "*" and grants_write:
            findings.append({
                "severity": "high",
                "issue": f"Policy '{name}' grants write access to all secrets via a wildcard resource pattern.",
            })
        elif resource_pattern == "*":
            findings.append({
                "severity": "medium",
                "issue": f"Policy '{name}' grants read access to all secrets via a wildcard resource pattern.",
            })
    return findings
