"""Flags SLO-bearing services burning error budget fast with no burn-rate alert configured."""

from typing import Any


def audit(slos: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for slo in slos:
        name = slo.get("service_name", "unknown")
        has_burn_rate_alert = slo.get("has_burn_rate_alert", False)
        current_burn_rate_multiple = slo.get("current_burn_rate_multiple", 1.0)
        error_budget_remaining_percent = slo.get("error_budget_remaining_percent", 100.0)

        if has_burn_rate_alert:
            continue

        if current_burn_rate_multiple >= 5 and error_budget_remaining_percent < 50:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} is burning its SLO error budget at {current_burn_rate_multiple}x "
                    f"the sustainable rate with only {error_budget_remaining_percent:.0f}% "
                    "remaining and no burn-rate alert configured."
                ),
            })
        elif current_burn_rate_multiple >= 2:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} is burning its SLO error budget at {current_burn_rate_multiple}x "
                    "the sustainable rate with no burn-rate alert configured."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} has no burn-rate alert configured for its SLO error budget."
                ),
            })
    return findings
