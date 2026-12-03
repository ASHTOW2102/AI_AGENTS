"""Flags SSH key pairs reused across multiple environments, so compromising one environment's key immediately grants access to every other environment sharing it."""
from typing import Any


def audit(instances: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if instances.get("key_pair_shared_across_environments"):
        findings.append({"severity": "high", "issue": "SSH key pair is shared across multiple environments."})
    return findings
