"""Flags repository branches with protection rules that allow force pushes or admin bypass of required reviews."""
from typing import Any


def audit(branch: dict) -> list[dict[str, str]]:
    findings = []
    if branch.get("allow_force_pushes"):
        findings.append({"severity": "high", "issue": "Branch protection allows force pushes."})
    if branch.get("required_reviews", 0) > 0 and branch.get("admins_can_bypass"):
        findings.append({"severity": "medium", "issue": "Admins can bypass required review count on this protected branch."})
    return findings
