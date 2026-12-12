"""Flags TLS listeners offering more weak cipher suites than the configured allowance."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("weak_cipher_count", 0)
    limit = resource.get("max_allowed_weak_ciphers")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Weak cipher suite count of {value} exceeds the configured limit of {limit}."})
    return findings
