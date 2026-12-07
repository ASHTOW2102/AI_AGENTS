"""Flags Kubernetes namespaces with no default-deny NetworkPolicy, leaving pod-to-pod traffic implicitly allowed across the entire namespace."""
from typing import Any


def audit(namespace: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not namespace.get("default_deny_network_policy_present"):
        findings.append({"severity": "high", "issue": "Namespace has no default-deny NetworkPolicy; pod-to-pod traffic is implicitly allowed."})
    return findings
