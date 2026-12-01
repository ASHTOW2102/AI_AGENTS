"""Flags Kubernetes namespaces with no resource quota, letting any workload in the namespace consume unbounded cluster capacity."""
from typing import Any


def audit(namespace: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not namespace.get("has_resource_quota"):
        findings.append({"severity": "high", "issue": "Namespace has no resource quota configured."})
    return findings
