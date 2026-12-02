"""Flags API gateways that key their response cache on the Host header without validating it, letting an attacker poison the shared cache with a forged host."""
from typing import Any


def audit(gateway: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if gateway.get("cache_key_includes_host_header") and not gateway.get("validates_host_header"):
        findings.append({"severity": "high", "issue": "Cache key includes the Host header, which is not validated, enabling cache poisoning."})
    return findings
