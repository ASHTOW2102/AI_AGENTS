"""Audit chaos-engineering experiment definitions for missing blast-radius containment."""
from typing import Any


def audit(experiments: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for exp in experiments:
        name = exp.get("name", "<unknown>")
        has_blast_radius_limit = exp.get("has_blast_radius_limit", False)
        targets_production = exp.get("targets_production", False)
        has_auto_abort = exp.get("has_auto_abort", False)

        if targets_production and not has_blast_radius_limit:
            findings.append({
                "severity": "high",
                "issue": f"Chaos experiment '{name}' targets production with no blast-radius limit configured.",
            })
        elif targets_production and not has_auto_abort:
            findings.append({
                "severity": "medium",
                "issue": f"Chaos experiment '{name}' targets production with no automatic abort condition.",
            })
    return findings
