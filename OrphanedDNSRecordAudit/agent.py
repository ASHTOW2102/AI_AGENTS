"""Audit DNS records for pointers to decommissioned endpoints."""
from typing import Any


def audit(dns_records: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for record in dns_records:
        name = record.get("name", "<unknown>")
        target_is_active = record.get("target_is_active", True)
        record_type = record.get("record_type", "")
        target_is_third_party = record.get("target_is_third_party", False)

        if not target_is_active and record_type in {"CNAME", "A"} and target_is_third_party:
            findings.append({
                "severity": "high",
                "issue": f"DNS record '{name}' ({record_type}) points at a decommissioned third-party target, risking takeover.",
            })
        elif not target_is_active:
            findings.append({
                "severity": "medium",
                "issue": f"DNS record '{name}' ({record_type}) points at an inactive target.",
            })
    return findings
