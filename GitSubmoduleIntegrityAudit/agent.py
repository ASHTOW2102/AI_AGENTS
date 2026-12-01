"""Flags repositories whose submodules track a branch instead of being pinned to a fixed commit SHA, letting the submodule's upstream silently change what gets pulled in."""
from typing import Any


def audit(repo: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if repo.get("has_submodules") and not repo.get("pins_submodules_to_commit_sha"):
        findings.append({"severity": "high", "issue": "Submodules are not pinned to a fixed commit SHA."})
    return findings
