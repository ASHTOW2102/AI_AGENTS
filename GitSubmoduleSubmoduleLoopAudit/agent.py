"""Flags repositories whose submodule dependency graph contains a cycle, causing recursive clone/update operations to hang or fail."""
from typing import Any


def audit(repository: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if repository.get("submodule_dependency_cycle_detected"):
        findings.append({"severity": "medium", "issue": "Submodule dependency graph contains a cycle, risking recursive clone/update hangs."})
    return findings
