"""Flags Kubernetes clusters with no cluster autoscaler enabled, so a node pool at capacity simply fails to schedule new pods instead of growing."""
from typing import Any


def audit(cluster: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not cluster.get("cluster_autoscaler_enabled"):
        findings.append({"severity": "medium", "issue": "Cluster has no cluster autoscaler enabled."})
    return findings
