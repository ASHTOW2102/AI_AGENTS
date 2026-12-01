"""Flags repositories with no pre-commit secret scanning, relying entirely on after-the-fact server-side scanning to catch a credential before it's ever pushed."""
from typing import Any


def audit(repo: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not repo.get("has_pre_commit_secret_scanning"):
        findings.append({"severity": "medium", "issue": "Repository has no pre-commit secret scanning."})
    return findings
