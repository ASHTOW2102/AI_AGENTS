"""Flags TLS certificate chains longer than the recommended maximum, risking validation issues on constrained clients."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("chain_length", 0)
    limit = resource.get("max_recommended_chain_length")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Certificate chain length of {value} exceeds the configured limit of {limit}."})
    return findings
