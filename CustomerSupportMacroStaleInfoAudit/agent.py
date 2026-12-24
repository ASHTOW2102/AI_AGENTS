"""Audit customer-support canned response macros for references to deprecated features or pricing."""
from typing import Any


def audit(macros: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for macro in macros:
        name = macro.get("name", "<unknown>")
        references_deprecated_feature = macro.get("references_deprecated_feature", False)
        references_old_pricing = macro.get("references_old_pricing", False)
        usage_last_30_days = macro.get("usage_last_30_days", 0)

        if references_old_pricing and usage_last_30_days > 0:
            findings.append({
                "severity": "high",
                "issue": f"Macro '{name}' references outdated pricing and was used {usage_last_30_days} time(s) in the last 30 days.",
            })
        elif references_deprecated_feature and usage_last_30_days > 0:
            findings.append({
                "severity": "medium",
                "issue": f"Macro '{name}' references a deprecated feature and was used {usage_last_30_days} time(s) in the last 30 days.",
            })
    return findings
