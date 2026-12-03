"""Flags databases with no idle-in-transaction timeout, letting an abandoned open transaction hold locks and block other queries indefinitely."""
from typing import Any


def audit(db: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not db.get("has_idle_in_transaction_timeout"):
        findings.append({"severity": "medium", "issue": "Database has no idle-in-transaction timeout."})
    return findings
