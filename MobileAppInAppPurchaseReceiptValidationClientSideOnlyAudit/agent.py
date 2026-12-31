"""Flags in-app purchase flows validating the receipt only on-device with no server check."""

from typing import Any


def audit(purchase_flows: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for flow in purchase_flows:
        name = flow.get("app_name", "unknown")
        validates_server_side = flow.get("validates_receipt_server_side", False)
        unlocks_consumable_content = flow.get("unlocks_consumable_content", False)
        monthly_revenue_at_risk = flow.get("monthly_revenue_at_risk", 0.0)

        if validates_server_side:
            continue

        if unlocks_consumable_content and monthly_revenue_at_risk > 1000:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} validates in-app purchase receipts only on-device, unlocking "
                    f"consumable content with an estimated ${monthly_revenue_at_risk:.2f}/month "
                    "at risk from a fabricated purchase on a patched client."
                ),
            })
        elif unlocks_consumable_content:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} validates in-app purchase receipts only on-device, unlocking "
                    "consumable content."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} validates in-app purchase receipts only on-device with no server "
                    "verification call."
                ),
            })
    return findings
