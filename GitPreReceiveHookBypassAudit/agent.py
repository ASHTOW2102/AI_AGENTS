"""Flags git server configurations that allow administrators or specific roles to bypass pre-receive hooks, letting policy-violating commits (secrets, large files) skip enforcement."""
from typing import Any


def audit(repository: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if repository.get("pre_receive_hooks_enabled") and repository.get("admin_bypass_allowed"):
        findings.append({"severity": "medium", "issue": "Pre-receive hooks can be bypassed by admins, letting policy-violating commits skip enforcement."})
    return findings
