"""Flags containers running with a writable root filesystem, letting a compromised process tamper with binaries or persist malware inside the container."""
from typing import Any


def audit(container: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not container.get("read_only_root_filesystem"):
        findings.append({"severity": "medium", "issue": "Container root filesystem is writable."})
    return findings
