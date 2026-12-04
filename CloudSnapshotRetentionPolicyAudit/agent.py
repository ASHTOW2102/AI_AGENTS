"""Flags cloud storage snapshots with no retention policy configured, risking indefinite storage cost growth or premature loss of recovery points."""
from typing import Any


def audit(snapshot_policy: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not snapshot_policy.get("retention_policy_configured"):
        findings.append({"severity": "low", "issue": "Snapshot has no retention policy configured."})
    return findings
