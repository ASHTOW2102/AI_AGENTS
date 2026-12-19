"""Audit cache invalidation for incomplete fanout to derived keys."""
from typing import Any


def audit(invalidations: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for invalidation in invalidations:
        name = invalidation.get("name", "<unknown>")
        derived_key_count = invalidation.get("derived_key_count", 0)
        keys_invalidated = invalidation.get("keys_invalidated", 0)

        if derived_key_count > keys_invalidated and derived_key_count > 0:
            missed = derived_key_count - keys_invalidated
            severity = "high" if missed >= 5 else "medium"
            findings.append({
                "severity": severity,
                "issue": f"Invalidation '{name}' misses {missed} derived cache key(s) tied to the same change.",
            })
    return findings
