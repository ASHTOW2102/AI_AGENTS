"""Flags git repositories with no tag protection rules, allowing release tags to be deleted or re-pointed after publication."""
from typing import Any


def audit(repository: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not repository.get("tag_protection_enabled"):
        findings.append({"severity": "medium", "issue": "Repository has no tag protection; release tags can be deleted or re-pointed."})
    return findings
