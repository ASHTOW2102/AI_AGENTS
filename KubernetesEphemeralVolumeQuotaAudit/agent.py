"""Flags pods using ephemeral storage volumes with no resource quota limit set, letting a single pod fill the node's local disk and evict other workloads."""
from typing import Any


def audit(pod: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if pod.get("uses_ephemeral_storage") and not pod.get("ephemeral_storage_limit_set"):
        findings.append({"severity": "medium", "issue": "Pod uses ephemeral storage with no limit set, risking node disk exhaustion."})
    return findings
