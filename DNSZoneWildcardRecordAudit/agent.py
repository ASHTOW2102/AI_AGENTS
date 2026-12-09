"""Flags DNS zones with wildcard records that could unintentionally resolve unexpected subdomains."""
from typing import Any


def audit(zone: dict) -> list[dict[str, str]]:
    findings = []
    records = zone.get("records", [])
    wildcard_records = [r for r in records if r.get("name", "").startswith("*.")]
    if wildcard_records and not zone.get("wildcard_intentional"):
        findings.append({"severity": "medium", "issue": f"{len(wildcard_records)} wildcard record(s) found without explicit intent flag."})
    return findings
