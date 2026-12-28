"""Flags scheduled price updates that don't reconcile carts holding a now-stale price."""

from typing import Any


def audit(price_updates: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for update in price_updates:
        name = update.get("product_id", "unknown")
        reconciles_active_carts = update.get("reconciles_active_carts_on_update", False)
        active_carts_holding_old_price = update.get("active_carts_holding_old_price", 0)
        price_change_percent = update.get("price_change_percent", 0.0)

        if reconciles_active_carts or active_carts_holding_old_price == 0:
            continue

        if abs(price_change_percent) >= 20:
            findings.append({
                "severity": "high",
                "issue": (
                    f"Product {name} has {active_carts_holding_old_price} active carts still "
                    f"holding the old price after a {price_change_percent:.0f}% price change "
                    "with no cart reconciliation, letting checkouts complete at a stale price."
                ),
            })
        elif abs(price_change_percent) >= 5:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"Product {name} has {active_carts_holding_old_price} active carts still "
                    f"holding the old price after a {price_change_percent:.0f}% price change."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"Product {name} has {active_carts_holding_old_price} active carts still "
                    "holding a now-stale price with no reconciliation."
                ),
            })
    return findings
