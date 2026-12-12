"""Flags connection pool checkouts that wait longer than the acceptable threshold to borrow a connection."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("borrow_wait_ms", 0)
    limit = resource.get("max_acceptable_borrow_wait_ms")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Connection borrow wait time of {value} exceeds the configured limit of {limit}."})
    return findings
