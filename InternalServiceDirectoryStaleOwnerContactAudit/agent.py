"""Flags catalog-registered services with a stale or unreachable owning team contact."""

from typing import Any


def audit(services: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for service in services:
        name = service.get("service_name", "unknown")
        owner_contact_is_stale = service.get("owner_contact_is_stale", False)
        is_production_critical = service.get("is_production_critical", False)
        days_since_contact_verified = service.get("days_since_contact_verified", 0)

        if not owner_contact_is_stale:
            continue

        if is_production_critical and days_since_contact_verified > 180:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} is production-critical with an owner contact unverified for "
                    f"{days_since_contact_verified} days, leaving nobody confirmed reachable "
                    "when it breaks."
                ),
            })
        elif is_production_critical:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} is production-critical with a stale owner contact."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} has a stale owner contact, last verified "
                    f"{days_since_contact_verified} days ago."
                ),
            })
    return findings
