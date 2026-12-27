"""Flags API clients still calling a deprecated API version close to or past its sunset date."""

from datetime import date
from typing import Any


def audit(clients: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for client in clients:
        name = client.get("client_name", "unknown")
        api_version = client.get("api_version", "")
        is_deprecated = client.get("is_deprecated", False)
        days_until_sunset = client.get("days_until_sunset", 999)
        request_volume = client.get("daily_request_volume", 0)
        has_migration_ticket = client.get("has_migration_ticket", False)

        if not is_deprecated:
            continue

        if days_until_sunset <= 0:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} is still calling deprecated API version {api_version} "
                    f"after its sunset date, sending {request_volume} requests/day that "
                    "will start failing without warning."
                ),
            })
        elif days_until_sunset <= 14 and not has_migration_ticket:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} is on deprecated API version {api_version} with only "
                    f"{days_until_sunset} days until sunset and no migration ticket tracked."
                ),
            })
        elif days_until_sunset <= 30 and request_volume > 1000:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} is a high-volume caller ({request_volume} requests/day) of "
                    f"deprecated API version {api_version}, sunsetting in {days_until_sunset} days."
                ),
            })
    return findings
