"""Flags repositories where client-side git hooks are tracked in a directory that gets symlinked or copied into .git/hooks automatically on checkout, letting a malicious commit execute arbitrary code on clone."""
from typing import Any


def audit(repository: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if repository.get("auto_installs_hooks_from_tracked_directory") and not repository.get("hook_install_requires_review"):
        findings.append({"severity": "high", "issue": "Repository auto-installs tracked hooks with no review step, risking code execution on checkout."})
    return findings
