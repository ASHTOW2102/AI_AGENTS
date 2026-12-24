"""Audit checkout flows for inventory reservation races that allow overselling of limited stock."""
from typing import Any


def audit(skus: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for sku in skus:
        name = sku.get("name", "<unknown>")
        reserves_stock_atomically = sku.get("reserves_stock_atomically", False)
        stock_level = sku.get("stock_level", 9999)
        concurrent_checkout_sessions = sku.get("concurrent_checkout_sessions", 0)

        if not reserves_stock_atomically and stock_level <= 10 and concurrent_checkout_sessions >= 5:
            findings.append({
                "severity": "high",
                "issue": f"SKU '{name}' has only {stock_level} units, non-atomic stock reservation, and {concurrent_checkout_sessions} concurrent checkouts, risking oversell.",
            })
        elif not reserves_stock_atomically and stock_level <= 10:
            findings.append({
                "severity": "medium",
                "issue": f"SKU '{name}' has low stock ({stock_level}) and non-atomic reservation.",
            })
    return findings
