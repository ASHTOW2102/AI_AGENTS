"""Flags sessions with no idle timeout configured, so a session left logged in on a shared or stolen device stays valid forever."""
from typing import Any


def audit(session: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not session.get("has_idle_timeout"):
        findings.append({"severity": "medium", "issue": "Session has no idle timeout configured."})
    return findings
