"""Flags subscription downgrades where premium feature access isn't revoked despite tier change."""

from typing import Any


def audit(downgrades: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for downgrade in downgrades:
        name = downgrade.get("customer_id", "unknown")
        billing_tier_updated = downgrade.get("billing_tier_updated", False)
        premium_access_revoked = downgrade.get("premium_feature_access_revoked", False)
        days_since_downgrade = downgrade.get("days_since_downgrade", 0)
        revenue_impact_monthly = downgrade.get("estimated_monthly_revenue_impact", 0.0)

        if not billing_tier_updated or premium_access_revoked:
            continue

        if days_since_downgrade > 30 and revenue_impact_monthly > 100:
            findings.append({
                "severity": "high",
                "issue": (
                    f"Customer {name} downgraded {days_since_downgrade} days ago but still has "
                    f"premium feature access, an estimated ${revenue_impact_monthly:.2f}/month "
                    "in unrevoked value."
                ),
            })
        elif days_since_downgrade > 30:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"Customer {name} downgraded {days_since_downgrade} days ago but still has "
                    "premium feature access."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"Customer {name} downgraded recently but premium feature access hasn't "
                    "been revoked yet."
                ),
            })
    return findings
