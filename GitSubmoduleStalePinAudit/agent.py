"""Flags git submodules pinned to a commit far behind the upstream default branch."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("commits_behind", 0)
    limit = resource.get("max_commits_behind")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Submodule commits behind upstream of {value} exceeds the configured limit of {limit}."})
    return findings
