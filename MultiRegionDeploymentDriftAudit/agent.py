"""Audit multi-region deployments for regions running a different application version than the rest of the fleet."""
from typing import Any


def audit(regions: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    versions = {r.get("version") for r in regions}
    if len(versions) <= 1:
        return findings

    version_counts: dict[str, int] = {}
    for r in regions:
        v = r.get("version")
        version_counts[v] = version_counts.get(v, 0) + 1
    majority_version = max(version_counts, key=version_counts.get)

    for region in regions:
        name = region.get("name", "<unknown>")
        version = region.get("version")
        days_behind = region.get("days_behind_majority", 0)
        if version != majority_version and days_behind >= 14:
            findings.append({
                "severity": "high",
                "issue": f"Region '{name}' has run version '{version}' for {days_behind}d while the rest of the fleet is on '{majority_version}'.",
            })
        elif version != majority_version:
            findings.append({
                "severity": "medium",
                "issue": f"Region '{name}' is on version '{version}' while the majority of the fleet is on '{majority_version}'.",
            })
    return findings
