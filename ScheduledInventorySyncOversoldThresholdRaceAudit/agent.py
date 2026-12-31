"""Flags inventory sync jobs whose schedule is too infrequent relative to checkout velocity."""

from typing import Any


def audit(sync_jobs: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for job in sync_jobs:
        name = job.get("product_sku", "unknown")
        sync_interval_seconds = job.get("sync_interval_seconds", 0)
        checkouts_per_second = job.get("peak_checkouts_per_second", 0.0)
        remaining_stock = job.get("remaining_stock_units", 0)
        uses_atomic_decrement = job.get("uses_atomic_decrement_at_checkout", False)

        if uses_atomic_decrement or checkouts_per_second == 0:
            continue

        potential_oversell = sync_interval_seconds * checkouts_per_second

        if potential_oversell >= remaining_stock and remaining_stock > 0:
            findings.append({
                "severity": "high",
                "issue": (
                    f"SKU {name} syncs stock every {sync_interval_seconds}s with no atomic "
                    f"decrement at checkout; at peak velocity that window could oversell all "
                    f"{remaining_stock} remaining units."
                ),
            })
        elif potential_oversell >= remaining_stock * 0.5:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"SKU {name} syncs stock every {sync_interval_seconds}s with no atomic "
                    "decrement, risking a significant oversell at peak checkout velocity."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"SKU {name} syncs stock every {sync_interval_seconds}s with no atomic "
                    "decrement at checkout."
                ),
            })
    return findings
