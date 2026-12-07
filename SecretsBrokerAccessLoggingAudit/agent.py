"""Flags secrets broker/vault deployments with access audit logging disabled, making it impossible to determine which identity read a given secret after a leak."""
from typing import Any


def audit(secrets_broker: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not secrets_broker.get("access_audit_logging_enabled"):
        findings.append({"severity": "high", "issue": "Secrets broker has access audit logging disabled, making post-leak investigation impossible."})
    return findings
