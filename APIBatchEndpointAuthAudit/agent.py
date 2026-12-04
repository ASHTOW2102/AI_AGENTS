"""Flags batch/bulk API endpoints that skip per-item authorization checks, allowing a caller to access or modify records they don't own via the batch path."""
from typing import Any


def audit(endpoint: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if endpoint.get("is_batch_endpoint") and not endpoint.get("per_item_authorization_enforced"):
        findings.append({"severity": "high", "issue": "Batch endpoint does not enforce per-item authorization checks."})
    return findings
