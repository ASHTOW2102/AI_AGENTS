"""Audit scheduled data exports for files written to intermediate storage without encryption at rest."""
from typing import Any


def audit(exports: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for exp in exports:
        name = exp.get("name", "<unknown>")
        encrypted_at_rest = exp.get("encrypted_at_rest", False)
        contains_sensitive_data = exp.get("contains_sensitive_data", False)
        retention_days = exp.get("retention_days", 0)

        if not encrypted_at_rest and contains_sensitive_data and retention_days > 0:
            findings.append({
                "severity": "high",
                "issue": f"Export '{name}' contains sensitive data, is unencrypted at rest, and is retained for {retention_days}d.",
            })
        elif not encrypted_at_rest and retention_days > 0:
            findings.append({
                "severity": "medium",
                "issue": f"Export '{name}' is unencrypted at rest and retained for {retention_days}d.",
            })
    return findings
