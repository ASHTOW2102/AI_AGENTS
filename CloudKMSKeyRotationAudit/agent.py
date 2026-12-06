"""Flags customer-managed KMS keys with automatic rotation disabled, leaving the same key material in use indefinitely."""
from typing import Any


def audit(kms_key: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if kms_key.get("is_customer_managed") and not kms_key.get("automatic_rotation_enabled"):
        findings.append({"severity": "medium", "issue": "Customer-managed KMS key has automatic rotation disabled."})
    return findings
