"""Audit cache invalidation logic for dependent keys that are not invalidated alongside the primary key they derive from."""
from typing import Any


def audit(entities: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for entity in entities:
        name = entity.get("name", "<unknown>")
        dependent_cache_keys = entity.get("dependent_cache_keys", [])
        invalidates_dependents_on_write = entity.get("invalidates_dependents_on_write", False)
        is_frequently_written = entity.get("is_frequently_written", False)

        if dependent_cache_keys and not invalidates_dependents_on_write and is_frequently_written:
            findings.append({
                "severity": "high",
                "issue": f"Entity '{name}' is written frequently but does not invalidate dependent cache keys {dependent_cache_keys}, risking stale reads.",
            })
        elif dependent_cache_keys and not invalidates_dependents_on_write:
            findings.append({
                "severity": "medium",
                "issue": f"Entity '{name}' has dependent cache keys {dependent_cache_keys} that are not invalidated on write.",
            })
    return findings
