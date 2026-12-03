"""Flags DNS records meant to support fast failover whose TTL is too high, so clients keep resolving to a dead target long after failover should have taken effect."""
from typing import Any


def audit(dns_record: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if dns_record.get("supports_fast_failover") and dns_record.get("ttl_seconds", 0) > 300:
        findings.append({"severity": "medium", "issue": f"TTL ({dns_record.get('ttl_seconds')}s) is too high for the intended fast failover."})
    return findings
