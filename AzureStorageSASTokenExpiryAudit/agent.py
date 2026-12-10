"""Flags Azure Storage SAS tokens issued with excessively long or no expiry, widening the exposure window if leaked."""
from typing import Any


def audit(sas_token: dict) -> list[dict[str, str]]:
    findings = []
    expiry_hours = sas_token.get("validity_hours")
    if expiry_hours is None:
        findings.append({"severity": "critical", "issue": "SAS token has no expiry set."})
    elif expiry_hours > 24:
        findings.append({"severity": "medium", "issue": f"SAS token validity of {expiry_hours}h exceeds the recommended 24h window."})
    if sas_token.get("permissions_include_delete") and sas_token.get("purpose") == "read_only_share":
        findings.append({"severity": "high", "issue": "Token intended for read-only sharing includes delete permission."})
    return findings
