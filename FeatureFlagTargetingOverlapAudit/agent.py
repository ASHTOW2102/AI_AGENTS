"""Flags feature flags whose targeting rules conflict with each other, leaving it ambiguous which rule actually applies to an overlapping user."""
from typing import Any


def audit(flag: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if flag.get("has_conflicting_targeting_rules"):
        findings.append({"severity": "medium", "issue": "Flag has conflicting targeting rules with ambiguous precedence."})
    return findings
