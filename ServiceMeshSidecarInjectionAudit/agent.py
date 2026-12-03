"""Flags mesh-managed namespaces with sidecar injection disabled, silently leaving workloads in that namespace outside the mesh's mTLS and policy enforcement."""
from typing import Any


def audit(namespace: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if namespace.get("is_mesh_managed_namespace") and not namespace.get("sidecar_injection_enabled"):
        findings.append({"severity": "medium", "issue": "Mesh-managed namespace has sidecar injection disabled, leaving workloads outside mesh policy enforcement."})
    return findings
