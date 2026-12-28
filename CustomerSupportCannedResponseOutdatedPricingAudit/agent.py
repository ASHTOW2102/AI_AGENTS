"""Flags canned support responses quoting pricing that no longer matches the published pricing page."""

from typing import Any


def audit(canned_responses: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for response in canned_responses:
        name = response.get("macro_name", "unknown")
        quotes_specific_price = response.get("quotes_specific_price_or_plan_detail", False)
        matches_current_pricing_page = response.get("matches_current_pricing_page", True)
        usage_count_last_30_days = response.get("usage_count_last_30_days", 0)

        if not quotes_specific_price or matches_current_pricing_page:
            continue

        if usage_count_last_30_days > 50:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} quotes pricing that no longer matches the current pricing page "
                    f"and was used {usage_count_last_30_days} times in the last 30 days, "
                    "likely misquoting many customers."
                ),
            })
        elif usage_count_last_30_days > 5:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} quotes pricing that no longer matches the current pricing page, "
                    f"used {usage_count_last_30_days} times in the last 30 days."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} quotes pricing that no longer matches the current pricing page, "
                    "though it's rarely used."
                ),
            })
    return findings
