"""Flags pods whose init containers have no backoff configured between restart attempts, hammering a dependency that is still starting up."""
from typing import Any


def audit(pod: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if pod.get("has_init_containers") and not pod.get("init_container_backoff_configured"):
        findings.append({"severity": "low", "issue": "Init containers have no restart backoff configured, risking hammering a slow-starting dependency."})
    return findings
