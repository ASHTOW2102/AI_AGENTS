"""Flags containers that override kernel sysctl parameters at the pod/container level, letting a single workload change kernel behavior shared by other tenants on the node."""
from typing import Any


def audit(container: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if container.get("sysctl_overrides") and not container.get("sysctls_namespaced"):
        findings.append({"severity": "medium", "issue": "Container overrides non-namespaced sysctls, affecting other workloads on the node."})
    return findings
