"""Flags git worktrees with an index.lock file older than the configured staleness threshold, indicating a crashed process left a lock that blocks all further operations."""
from typing import Any


def audit(worktree: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    lock_age_seconds = worktree.get("index_lock_age_seconds", 0)
    threshold_seconds = worktree.get("stale_lock_threshold_seconds", 600)
    if worktree.get("index_lock_present") and lock_age_seconds > threshold_seconds:
        findings.append({"severity": "low", "issue": f"index.lock has existed for {lock_age_seconds}s, likely left by a crashed process."})
    return findings
