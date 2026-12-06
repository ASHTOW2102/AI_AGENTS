"""Flags feature flag rollout percentages split across multiple targeting rules whose sum does not equal 100, causing users to fall through to an unintended default."""
from typing import Any


def audit(flag: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    rule_percentages = flag.get("rule_percentages", [])
    if rule_percentages and sum(rule_percentages) != 100:
        findings.append({"severity": "low", "issue": f"Targeting rule percentages sum to {sum(rule_percentages)}, not 100."})
    return findings
