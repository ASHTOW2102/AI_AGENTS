"""Flags cloud accounts with daily spend that has spiked beyond the configured anomaly ratio relative to the trailing average, with no billing anomaly alert configured to catch it."""
from typing import Any


def audit(account: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    today_spend = account.get("today_spend_usd", 0)
    trailing_avg = account.get("trailing_average_spend_usd")
    anomaly_ratio = account.get("anomaly_ratio", 2.0)
    if trailing_avg and today_spend > trailing_avg * anomaly_ratio and not account.get("billing_anomaly_alert_configured"):
        findings.append({"severity": "medium", "issue": "Spend has spiked well above the trailing average with no billing anomaly alert configured."})
    return findings
