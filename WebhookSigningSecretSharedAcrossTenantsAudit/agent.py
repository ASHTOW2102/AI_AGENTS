"""Flags multi-tenant webhook systems that reuse one signing secret across all tenants."""

from typing import Any


def audit(webhook_systems: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for system in webhook_systems:
        name = system.get("system_name", "unknown")
        is_multi_tenant = system.get("is_multi_tenant", False)
        uses_per_tenant_secret = system.get("uses_per_tenant_signing_secret", False)
        tenant_count = system.get("tenant_count", 0)
        validates_tenant_id_in_payload = system.get("validates_tenant_id_in_payload", False)

        if not is_multi_tenant or uses_per_tenant_secret:
            continue

        if not validates_tenant_id_in_payload and tenant_count > 1:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} signs webhooks for {tenant_count} tenants with one shared secret "
                    "and does not validate the tenant ID in the payload, so any tenant can "
                    "forge a webhook that another tenant's endpoint accepts."
                ),
            })
        elif tenant_count > 1:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} signs webhooks for {tenant_count} tenants with one shared secret, "
                    "which still lets any tenant who learns the secret forge payloads."
                ),
            })
    return findings
