"""Flags processes that spawn child processes which inherit the full parent environment while that environment contains secrets, handing every child process credentials it may not need."""
from typing import Any


def audit(process: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if process.get("spawns_child_processes") and process.get("child_inherits_full_env") and process.get("env_contains_secrets"):
        findings.append({"severity": "high", "issue": "Child processes inherit the full parent environment, which contains secrets."})
    return findings
