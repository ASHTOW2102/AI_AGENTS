"""Flags Kubernetes deployments without a PodDisruptionBudget, risking full outage during voluntary node drains."""
from typing import Any


def audit(deployment: dict) -> list[dict[str, str]]:
    findings = []
    if deployment.get("replicas", 1) > 1 and not deployment.get("pdb_configured"):
        findings.append({"severity": "high", "issue": "Multi-replica deployment has no PodDisruptionBudget configured."})
    min_available = deployment.get("pdb_min_available")
    replicas = deployment.get("replicas", 1)
    if min_available is not None and min_available >= replicas:
        findings.append({"severity": "medium", "issue": "PodDisruptionBudget min_available equals or exceeds replica count, blocking all voluntary disruption."})
    return findings
