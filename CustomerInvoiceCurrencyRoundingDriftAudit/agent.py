"""Flags invoices whose line-item rounding drifts from the stated total beyond the currency's smallest unit."""

from typing import Any


def audit(invoices: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for invoice in invoices:
        name = invoice.get("invoice_id", "unknown")
        computed_total = invoice.get("computed_line_item_total", 0.0)
        stated_total = invoice.get("stated_invoice_total", 0.0)
        currency_smallest_unit = invoice.get("currency_smallest_unit", 0.01)
        is_zero_decimal_currency = invoice.get("is_zero_decimal_currency", False)
        monthly_invoice_volume = invoice.get("monthly_invoice_volume", 0)

        unit = 1.0 if is_zero_decimal_currency else currency_smallest_unit
        drift = abs(computed_total - stated_total)

        if drift <= unit:
            continue

        if monthly_invoice_volume > 10_000:
            findings.append({
                "severity": "high",
                "issue": (
                    f"Invoice {name} has a rounding drift of {drift:.4f} between line items "
                    f"and stated total, and this invoice type recurs {monthly_invoice_volume} "
                    "times/month, compounding into a material reconciliation gap."
                ),
            })
        elif drift > unit * 5:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"Invoice {name} has a rounding drift of {drift:.4f}, well beyond the "
                    "currency's smallest unit."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"Invoice {name} has a rounding drift of {drift:.4f} between line items "
                    "and stated total."
                ),
            })
    return findings
