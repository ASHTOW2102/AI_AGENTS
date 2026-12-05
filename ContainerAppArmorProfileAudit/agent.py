"""Flags containers running with the AppArmor profile set to unconfined, removing mandatory access control restrictions on syscalls and file access."""
from typing import Any


def audit(container: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if container.get("apparmor_profile", "unconfined") == "unconfined":
        findings.append({"severity": "high", "issue": "Container runs with AppArmor profile unconfined, removing MAC restrictions."})
    return findings
