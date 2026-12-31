"""Flags billing runs converting currency using an exchange rate snapshot older than the refresh interval."""

from typing import Any


def audit(billing_runs: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for run in billing_runs:
        name = run.get("billing_run_id", "unknown")
        rate_snapshot_age_hours = run.get("exchange_rate_snapshot_age_hours", 0)
        provider_refresh_interval_hours = run.get("provider_refresh_interval_hours", 24)
        affected_invoice_count = run.get("affected_invoice_count", 0)
        currency_pair_volatility = run.get("currency_pair_volatility", "low")

        if rate_snapshot_age_hours <= provider_refresh_interval_hours:
            continue

        if currency_pair_volatility == "high" and affected_invoice_count > 100:
            findings.append({
                "severity": "high",
                "issue": (
                    f"Billing run {name} used an exchange rate snapshot "
                    f"{rate_snapshot_age_hours}h old, beyond the "
                    f"{provider_refresh_interval_hours}h refresh interval, on a highly "
                    f"volatile currency pair across {affected_invoice_count} invoices."
                ),
            })
        elif affected_invoice_count > 100:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"Billing run {name} used an exchange rate snapshot "
                    f"{rate_snapshot_age_hours}h old, beyond the "
                    f"{provider_refresh_interval_hours}h refresh interval."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"Billing run {name} used an exchange rate snapshot "
                    f"{rate_snapshot_age_hours}h old, beyond the refresh interval."
                ),
            })
    return findings
