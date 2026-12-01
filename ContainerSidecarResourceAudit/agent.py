"""Flags sidecar containers with no resource requests set, letting them silently compete with the main container for node resources under the scheduler's radar."""
from typing import Any


def audit(sidecar: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not sidecar.get("has_resource_requests_set"):
        findings.append({"severity": "medium", "issue": "Sidecar container has no resource requests set."})
    return findings
