"""Flags encryption configurations that silently fall back to a provider-managed key when the customer-managed key is unavailable, instead of failing the request."""
from typing import Any


def audit(encryption_config: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if encryption_config.get("requires_customer_managed_key") and encryption_config.get("falls_back_to_provider_key_on_failure"):
        findings.append({"severity": "high", "issue": "Encryption silently falls back to a provider-managed key instead of failing when the CMK is unavailable."})
    return findings
