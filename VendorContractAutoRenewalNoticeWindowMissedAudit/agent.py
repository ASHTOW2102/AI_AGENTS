"""Flags auto-renewing vendor contracts with an approaching notice deadline and no review scheduled."""

from typing import Any


def audit(contracts: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for contract in contracts:
        name = contract.get("vendor_name", "unknown")
        has_auto_renewal = contract.get("has_auto_renewal_clause", False)
        days_until_notice_deadline = contract.get("days_until_cancellation_notice_deadline", 999)
        review_scheduled = contract.get("internal_review_scheduled", False)
        annual_contract_value = contract.get("annual_contract_value", 0.0)

        if not has_auto_renewal or review_scheduled:
            continue

        if days_until_notice_deadline <= 14 and annual_contract_value > 50_000:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name}'s auto-renewal cancellation notice deadline is in "
                    f"{days_until_notice_deadline} days with no internal review scheduled, "
                    f"locking in ${annual_contract_value:.2f}/year for another term if missed."
                ),
            })
        elif days_until_notice_deadline <= 30:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name}'s auto-renewal cancellation notice deadline is in "
                    f"{days_until_notice_deadline} days with no internal review scheduled."
                ),
            })
        elif days_until_notice_deadline <= 60:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name}'s auto-renewal cancellation notice deadline is approaching in "
                    f"{days_until_notice_deadline} days with no review scheduled yet."
                ),
            })
    return findings
