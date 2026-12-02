"""Flags shared feature branches (multiple contributors pushing to the same branch) that still allow force pushes, risking silently discarded commits from a teammate."""
from typing import Any


def audit(branch: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if branch.get("is_shared_feature_branch") and branch.get("allows_force_push"):
        findings.append({"severity": "medium", "issue": "Shared feature branch allows force pushes, risking silently discarded teammate commits."})
    return findings
