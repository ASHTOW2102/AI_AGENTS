"""Flags repositories that accept unsigned commits with an author email matching a trusted contributor, allowing identity spoofing in commit history and blame."""
from typing import Any


def audit(repository: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not repository.get("requires_signed_commits") and repository.get("blocks_unverified_author_email") is False:
        findings.append({"severity": "medium", "issue": "Repository accepts unsigned commits with unverified author emails, allowing identity spoofing."})
    return findings
