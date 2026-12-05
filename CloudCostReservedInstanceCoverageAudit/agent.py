"""Flags accounts whose on-demand compute spend ratio has exceeded the configured threshold, indicating under-utilized reserved instance/savings plan coverage."""
from typing import Any


def audit(account: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    on_demand_ratio = account.get("on_demand_spend_ratio", 0)
    threshold = account.get("max_acceptable_on_demand_ratio")
    if threshold and on_demand_ratio > threshold:
        findings.append({"severity": "low", "issue": f"On-demand spend ratio ({on_demand_ratio}) exceeds the threshold ({threshold}), indicating low reserved coverage."})
    return findings
