"""Flags WebSocket connections left open idle longer than the configured timeout."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("idle_seconds", 0)
    limit = resource.get("max_idle_timeout_s")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"WebSocket idle duration of {value} exceeds the configured limit of {limit}."})
    return findings
