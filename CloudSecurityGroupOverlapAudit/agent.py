"""Flags security groups that open a sensitive administrative port (SSH, RDP) to 0.0.0.0/0."""
from typing import Any


_SENSITIVE_PORTS = (22, 3389)


def audit(security_group: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if security_group.get("open_to_0_0_0_0") and security_group.get("port") in _SENSITIVE_PORTS:
        findings.append({"severity": "high", "issue": f"Port {security_group.get('port')} is open to 0.0.0.0/0."})
    return findings
