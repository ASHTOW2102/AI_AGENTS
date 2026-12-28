"""Flags features requesting background location when only foreground access is actually needed."""

from typing import Any


def audit(features: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for feature in features:
        name = feature.get("feature_name", "unknown")
        requests_background_location = feature.get("requests_background_location", False)
        functionally_needs_background = feature.get("functionally_needs_background_access", False)
        collects_location_when_closed = feature.get("collects_location_when_app_closed", False)
        user_count = feature.get("active_user_count", 0)

        if not requests_background_location or functionally_needs_background:
            continue

        if collects_location_when_closed and user_count > 10_000:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} requests background location it doesn't functionally need and "
                    f"actively collects location while the app is closed, across "
                    f"{user_count} active users."
                ),
            })
        elif collects_location_when_closed:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} requests background location it doesn't functionally need and "
                    "collects location while the app is closed."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} requests background location permission it doesn't functionally "
                    "need, even though it isn't currently collecting data while closed."
                ),
            })
    return findings
