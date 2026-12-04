"""Flags IAM policies that grant wildcard ("*") actions or resources, giving far broader access than the role actually needs."""
from typing import Any


def audit(policy_statement: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    actions = policy_statement.get("actions", [])
    resources = policy_statement.get("resources", [])
    if policy_statement.get("effect") == "Allow" and "*" in actions:
        findings.append({"severity": "high", "issue": "IAM statement grants wildcard (\"*\") actions."})
    if policy_statement.get("effect") == "Allow" and "*" in resources:
        findings.append({"severity": "high", "issue": "IAM statement grants access to wildcard (\"*\") resources."})
    return findings
