"""Flags security group rules that open a port to 0.0.0.0/0 for a sensitive service port (e.g. SSH, RDP, database ports) instead of a scoped CIDR range."""
from typing import Any


def audit(rule: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    sensitive_ports = {22, 3389, 3306, 5432, 6379, 27017}
    if rule.get("cidr") == "0.0.0.0/0" and rule.get("port") in sensitive_ports:
        findings.append({"severity": "high", "issue": f"Sensitive port {rule.get('port')} is open to 0.0.0.0/0."})
    return findings
