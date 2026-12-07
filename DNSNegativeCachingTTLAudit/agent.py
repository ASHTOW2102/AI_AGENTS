"""Flags DNS zones with a SOA negative caching TTL (minimum field) set too high, causing resolvers to cache NXDOMAIN responses long after a record has been correctly added."""
from typing import Any


def audit(zone: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    negative_ttl = zone.get("soa_negative_caching_ttl", 0)
    max_recommended = zone.get("max_recommended_negative_ttl", 3600)
    if negative_ttl > max_recommended:
        findings.append({"severity": "low", "issue": f"SOA negative caching TTL ({negative_ttl}s) exceeds the recommended maximum ({max_recommended}s)."})
    return findings
