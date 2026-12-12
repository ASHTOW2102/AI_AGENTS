"""Flags git repositories whose total size exceeds the recommended threshold for clone performance."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("repo_size_mb", 0)
    limit = resource.get("max_recommended_repo_size_mb")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Repository size of {value} exceeds the configured limit of {limit}."})
    return findings
