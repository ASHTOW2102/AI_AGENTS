"""Flags service account keys that have never been rotated since creation."""

from typing import Any


def audit(keys: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for key in keys:
        name = key.get("key_identifier", "unknown")
        age_days = key.get("age_days", 0)
        ever_rotated = key.get("ever_rotated", False)
        grants_broad_permissions = key.get("grants_broad_permissions", False)
        used_in_production = key.get("used_in_production", False)

        if ever_rotated:
            continue

        if age_days >= 365 and grants_broad_permissions and used_in_production:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} has never been rotated in {age_days} days, grants broad "
                    "permissions, and is used in production, a long-lived credential whose "
                    "exposure history can't be ruled out."
                ),
            })
        elif age_days >= 365:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} has never been rotated in {age_days} days."
                ),
            })
        elif age_days >= 180:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} has never been rotated since creation {age_days} days ago."
                ),
            })
    return findings
