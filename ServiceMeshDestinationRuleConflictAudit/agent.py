"""Flags service mesh destination rules that define conflicting traffic policies for the same host, causing the mesh's config resolution order to apply an unintended policy."""
from typing import Any


def audit(destination_rules: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if destination_rules.get("duplicate_host_rule_count", 0) > 1:
        findings.append({"severity": "medium", "issue": "Multiple destination rules target the same host with conflicting traffic policies."})
    return findings
