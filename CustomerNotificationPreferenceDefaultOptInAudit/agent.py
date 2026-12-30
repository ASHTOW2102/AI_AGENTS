"""Flags new notification channels defaulted to opt-in for existing customers without explicit consent."""

from typing import Any


def audit(channels: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for channel in channels:
        name = channel.get("channel_name", "unknown")
        defaults_existing_customers_opted_in = channel.get("defaults_existing_customers_opted_in", False)
        requires_affirmative_consent_in_region = channel.get("requires_affirmative_consent_in_region", False)
        affected_customer_count = channel.get("affected_customer_count", 0)
        is_marketing_channel = channel.get("is_marketing_channel", False)

        if not defaults_existing_customers_opted_in:
            continue

        if requires_affirmative_consent_in_region and is_marketing_channel:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} defaulted {affected_customer_count} existing customers to "
                    "opted-in without affirmative consent, in a region that requires it for "
                    "marketing channels."
                ),
            })
        elif requires_affirmative_consent_in_region:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} defaulted {affected_customer_count} existing customers to "
                    "opted-in without affirmative consent in a region that requires it."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} defaulted {affected_customer_count} existing customers to "
                    "opted-in without an explicit consent step."
                ),
            })
    return findings
