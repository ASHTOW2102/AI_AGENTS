"""Flags feature flags that have remained fully rolled out or fully off for an extended period without cleanup."""
from typing import Any


def audit(flag: dict) -> list[dict[str, str]]:
    findings = []
    days_static = flag.get("days_at_current_state", 0)
    rollout = flag.get("rollout_percentage", 0)
    if days_static > 90 and rollout in (0, 100):
        findings.append({"severity": "low", "issue": f"Flag has been stuck at {rollout}% rollout for {days_static} days and should be cleaned up."})
    if flag.get("is_deprecated") and flag.get("still_referenced_in_code"):
        findings.append({"severity": "medium", "issue": "Deprecated flag is still referenced in code."})
    return findings
