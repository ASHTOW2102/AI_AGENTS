"""Flags Redis cluster slot migrations that have stalled with more pending slots than expected."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("pending_slot_migrations", 0)
    limit = resource.get("max_pending_migrations")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Pending slot migrations of {value} exceeds the configured limit of {limit}."})
    return findings
