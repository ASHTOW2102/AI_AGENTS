"""Audit container definitions for unnecessary privileged mode."""
from typing import Any


def audit(containers: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for container in containers:
        name = container.get("name", "<unknown>")
        is_privileged = container.get("is_privileged", False)
        needs_host_device_access = container.get("needs_host_device_access", False)
        is_internet_facing = container.get("is_internet_facing", False)

        if is_privileged and not needs_host_device_access and is_internet_facing:
            findings.append({
                "severity": "high",
                "issue": f"Internet-facing container '{name}' runs privileged with no host-device requirement.",
            })
        elif is_privileged and not needs_host_device_access:
            findings.append({
                "severity": "medium",
                "issue": f"Container '{name}' runs privileged without needing host-device access.",
            })
    return findings
