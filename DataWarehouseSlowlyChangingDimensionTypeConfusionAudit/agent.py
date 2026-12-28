"""Flags dimension tables using Type 1 overwrite semantics where consumers expect Type 2 history."""

from typing import Any


def audit(dimensions: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for dim in dimensions:
        name = dim.get("dimension_table", "unknown")
        implementation_type = dim.get("scd_implementation_type", "")
        downstream_assumes_type2 = dim.get("downstream_reports_assume_type2", False)
        attribute_change_frequency_per_month = dim.get("attribute_change_frequency_per_month", 0)
        used_in_historical_reporting = dim.get("used_in_historical_reporting", False)

        if implementation_type != "type1" or not downstream_assumes_type2:
            continue

        if used_in_historical_reporting and attribute_change_frequency_per_month > 5:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} uses Type 1 (overwrite) semantics but downstream historical "
                    f"reports assume Type 2 history, and the dimension changes "
                    f"{attribute_change_frequency_per_month} times/month, rewriting past "
                    "reports every time it changes."
                ),
            })
        elif used_in_historical_reporting:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} uses Type 1 (overwrite) semantics but downstream historical "
                    "reports assume Type 2 history."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} uses Type 1 semantics where some downstream consumer expects "
                    "Type 2 history, though not yet in historical reporting."
                ),
            })
    return findings
