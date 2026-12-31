"""Flags account merges that sum loyalty points without checking for prior merge history."""

from typing import Any


def audit(merges: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for merge in merges:
        name = merge.get("merge_id", "unknown")
        checks_prior_merge_history = merge.get("checks_prior_merge_history", False)
        combined_points = merge.get("combined_loyalty_points", 0)
        source_accounts_share_referral = merge.get("source_accounts_share_referral_origin", False)
        points_redeemable_for_cash_value = merge.get("points_redeemable_for_cash_value", False)

        if checks_prior_merge_history or not source_accounts_share_referral:
            continue

        if points_redeemable_for_cash_value and combined_points > 10_000:
            findings.append({
                "severity": "high",
                "issue": (
                    f"Merge {name} combines {combined_points} loyalty points from accounts "
                    "sharing a referral origin with no prior-merge check, and the points are "
                    "redeemable for cash value, risking a double-counted payout."
                ),
            })
        elif combined_points > 10_000:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"Merge {name} combines {combined_points} loyalty points from accounts "
                    "sharing a referral origin with no prior-merge check."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"Merge {name} combines loyalty points with no prior-merge check, though "
                    "the balance involved is currently small."
                ),
            })
    return findings
