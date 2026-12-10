"""Flags repositories with large binary files committed directly instead of being tracked through Git LFS."""
from typing import Any


def audit(repo: dict) -> list[dict[str, str]]:
    findings = []
    large_files = [f for f in repo.get("files", []) if f.get("size_mb", 0) > 10]
    untracked_large = [f for f in large_files if not f.get("lfs_tracked")]
    if untracked_large:
        findings.append({"severity": "medium", "issue": f"{len(untracked_large)} large file(s) over 10MB are not tracked via Git LFS."})
    return findings
