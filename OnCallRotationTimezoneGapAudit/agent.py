"""Flags on-call rotation handoffs that land outside any covering member's working hours."""

from typing import Any


def audit(rotations: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for rotation in rotations:
        name = rotation.get("rotation_name", "unknown")
        handoff_hour_utc = rotation.get("handoff_hour_utc", 0)
        member_offset_hours = rotation.get("member_utc_offset_hours", 0)
        is_primary_oncall_service = rotation.get("is_primary_oncall_service", False)
        has_secondary_coverage = rotation.get("has_secondary_coverage", False)

        local_hour = (handoff_hour_utc + member_offset_hours) % 24
        is_night_handoff = local_hour < 6 or local_hour >= 23

        if is_night_handoff and is_primary_oncall_service and not has_secondary_coverage:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} hands off at {local_hour:02d}:00 local time for the on-call "
                    "engineer with no secondary coverage, risking a missed page during handoff."
                ),
            })
        elif is_night_handoff and is_primary_oncall_service:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} hands off at {local_hour:02d}:00 local time for the on-call "
                    "engineer, which is outside normal waking hours."
                ),
            })
        elif is_night_handoff:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} hands off at {local_hour:02d}:00 local time for a non-primary "
                    "rotation, still worth reviewing."
                ),
            })
    return findings
