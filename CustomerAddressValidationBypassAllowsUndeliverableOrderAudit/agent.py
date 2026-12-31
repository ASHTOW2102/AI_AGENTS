"""Flags checkout flows allowing orders to submit despite an unresolved address validation warning."""

from typing import Any


def audit(checkouts: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for checkout in checkouts:
        name = checkout.get("checkout_flow_name", "unknown")
        allows_bypass_of_validation_warning = checkout.get("allows_bypass_of_validation_warning", False)
        recent_bypass_rate_percent = checkout.get("recent_bypass_rate_percent", 0.0)
        undeliverable_rate_after_bypass_percent = checkout.get("undeliverable_rate_after_bypass_percent", 0.0)
        average_reshipment_cost = checkout.get("average_reshipment_cost", 0.0)

        if not allows_bypass_of_validation_warning or recent_bypass_rate_percent == 0:
            continue

        if undeliverable_rate_after_bypass_percent >= 30 and average_reshipment_cost > 0:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} lets customers bypass address validation warnings, and "
                    f"{undeliverable_rate_after_bypass_percent:.0f}% of bypassed orders turn "
                    f"out undeliverable, each costing an average ${average_reshipment_cost:.2f} "
                    "to reship or refund."
                ),
            })
        elif undeliverable_rate_after_bypass_percent >= 10:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} lets customers bypass address validation warnings, with "
                    f"{undeliverable_rate_after_bypass_percent:.0f}% of bypassed orders "
                    "turning out undeliverable."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} lets customers bypass address validation warnings at a "
                    f"{recent_bypass_rate_percent:.0f}% rate."
                ),
            })
    return findings
