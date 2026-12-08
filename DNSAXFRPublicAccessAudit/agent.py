"""Flags authoritative DNS servers that respond to unauthenticated AXFR zone transfer requests from arbitrary clients, leaking the entire zone's record set."""
from typing import Any


def audit(dns_server: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if dns_server.get("allows_axfr_from_any_client"):
        findings.append({"severity": "high", "issue": "DNS server allows unauthenticated AXFR zone transfer from any client, leaking the full zone."})
    return findings
