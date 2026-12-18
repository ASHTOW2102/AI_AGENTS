"""Audit shipped features for sustained near-zero usage."""
from typing import Any


def audit(features: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for feature in features:
        name = feature.get("name", "<unknown>")
        monthly_active_users = feature.get("monthly_active_users", 0)
        months_tracked = feature.get("months_tracked", 0)
        maintenance_cost_hours_per_month = feature.get("maintenance_cost_hours_per_month", 0)

        if monthly_active_users < 5 and months_tracked >= 6 and maintenance_cost_hours_per_month > 5:
            findings.append({
                "severity": "medium",
                "issue": f"Feature '{name}' has had under 5 monthly active users for {months_tracked} months but still costs {maintenance_cost_hours_per_month}h/month to maintain.",
            })
        elif monthly_active_users < 5 and months_tracked >= 6:
            findings.append({
                "severity": "low",
                "issue": f"Feature '{name}' has had under 5 monthly active users for {months_tracked} months.",
            })
    return findings
