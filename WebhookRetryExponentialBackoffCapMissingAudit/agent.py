"""Flags webhook retry policies using exponential backoff with no maximum delay cap."""

from typing import Any


def audit(policies: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for policy in policies:
        name = policy.get("webhook_name", "unknown")
        uses_exponential_backoff = policy.get("uses_exponential_backoff", False)
        has_max_delay_cap = policy.get("has_max_delay_cap", False)
        max_retry_attempts = policy.get("max_retry_attempts", 0)
        is_critical_integration = policy.get("is_critical_integration", False)

        if not uses_exponential_backoff or has_max_delay_cap:
            continue

        if max_retry_attempts >= 10 and is_critical_integration:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} uses exponential backoff with no max delay cap across "
                    f"{max_retry_attempts} retry attempts on a critical integration, letting "
                    "the delay balloon to hours and effectively abandon delivery."
                ),
            })
        elif max_retry_attempts >= 10:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} uses exponential backoff with no max delay cap across "
                    f"{max_retry_attempts} retry attempts."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} uses exponential backoff with no max delay cap configured."
                ),
            })
    return findings
