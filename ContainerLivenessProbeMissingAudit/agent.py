"""Flags containers with no liveness probe configured, preventing the orchestrator from automatically restarting a hung or deadlocked process."""
from typing import Any


def audit(container: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not container.get("liveness_probe_configured"):
        findings.append({"severity": "medium", "issue": "Container has no liveness probe; a hung process will not be automatically restarted."})
    return findings
