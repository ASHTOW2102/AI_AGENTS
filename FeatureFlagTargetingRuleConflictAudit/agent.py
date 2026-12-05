"""Flags feature flags with overlapping targeting rules that resolve to contradictory outcomes for the same user segment."""
from typing import Any


def audit(flag: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if flag.get("has_overlapping_targeting_rules") and not flag.get("rule_priority_defined"):
        findings.append({"severity": "medium", "issue": "Flag has overlapping targeting rules with no defined priority, risking contradictory outcomes."})
    return findings
