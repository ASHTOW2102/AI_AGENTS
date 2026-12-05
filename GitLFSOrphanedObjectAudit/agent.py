"""Flags Git LFS objects stored in the remote that no longer have any referencing commit reachable from a branch or tag, wasting storage."""
from typing import Any


def audit(lfs_object: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if lfs_object.get("referencing_commit_count", 0) == 0:
        findings.append({"severity": "low", "issue": "LFS object has no reachable referencing commit and may be orphaned."})
    return findings
