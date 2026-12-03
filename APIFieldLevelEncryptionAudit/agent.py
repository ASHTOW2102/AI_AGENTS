"""Flags PII fields with no field-level encryption, leaving them readable in plaintext to anyone with database access even if transport and disk encryption are in place."""
from typing import Any


def audit(field: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if field.get("is_pii") and not field.get("field_level_encrypted"):
        findings.append({"severity": "high", "issue": "PII field has no field-level encryption."})
    return findings
