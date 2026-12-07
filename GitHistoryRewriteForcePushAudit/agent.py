"""Flags repositories that permit force-pushes to the default branch, allowing published history to be rewritten and prior commits silently erased."""
from typing import Any


def audit(repository: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if repository.get("force_push_allowed_on_default_branch"):
        findings.append({"severity": "high", "issue": "Force-push is allowed on the default branch, risking silent history rewrites."})
    return findings
