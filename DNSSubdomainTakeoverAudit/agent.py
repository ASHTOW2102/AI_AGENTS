"""Flags DNS CNAME records pointing at a deprovisioned or unclaimed third-party service endpoint, allowing an attacker to claim the dangling resource and take over the subdomain."""
from typing import Any


def audit(dns_record: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if dns_record.get("record_type") == "CNAME" and dns_record.get("target_is_deprovisioned"):
        findings.append({"severity": "high", "issue": "CNAME points at a deprovisioned third-party endpoint, risking subdomain takeover."})
    return findings
