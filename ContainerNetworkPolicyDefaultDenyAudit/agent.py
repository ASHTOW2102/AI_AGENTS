"""Flags Kubernetes namespaces with no default-deny network policy, leaving every pod able to reach every other pod by default."""
from typing import Any


def audit(namespace: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not namespace.get("has_default_deny_network_policy"):
        findings.append({"severity": "high", "issue": "Namespace has no default-deny network policy; all pod-to-pod traffic is allowed by default."})
    return findings
