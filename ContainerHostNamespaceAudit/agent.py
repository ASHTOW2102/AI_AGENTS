"""Flags containers sharing the host's PID or network namespace, which lets them see and interact with host processes and network interfaces directly."""
from typing import Any


def audit(container: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if container.get("shares_host_pid_namespace") or container.get("shares_host_network_namespace"):
        findings.append({"severity": "high", "issue": "Container shares the host's PID and/or network namespace."})
    return findings
