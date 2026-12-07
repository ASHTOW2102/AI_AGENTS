"""Flags service mesh namespaces with no default-deny authorization policy, implicitly allowing any workload in the mesh to call any other workload."""
from typing import Any


def audit(namespace: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not namespace.get("default_deny_policy_present"):
        findings.append({"severity": "high", "issue": "Namespace has no default-deny authorization policy; all mesh traffic is implicitly allowed."})
    return findings
