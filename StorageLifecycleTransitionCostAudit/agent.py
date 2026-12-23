"""Audit object storage lifecycle rules for objects that are cheaper to delete than to keep transitioning between tiers."""
from typing import Any


def audit(buckets: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for bucket in buckets:
        name = bucket.get("name", "<unknown>")
        has_lifecycle_rule = bucket.get("has_lifecycle_rule", False)
        avg_object_age_days = bucket.get("avg_object_age_days", 0)
        size_gb = bucket.get("size_gb", 0)

        if not has_lifecycle_rule and size_gb >= 1000 and avg_object_age_days >= 365:
            findings.append({
                "severity": "high",
                "issue": f"Bucket '{name}' holds {size_gb}GB averaging {avg_object_age_days}d old with no lifecycle rule to transition or expire it.",
            })
        elif not has_lifecycle_rule and avg_object_age_days >= 180:
            findings.append({
                "severity": "medium",
                "issue": f"Bucket '{name}' has objects averaging {avg_object_age_days}d old with no lifecycle rule configured.",
            })
    return findings
