"""Flags recommendation models retrained on exposure-biased click logs with no correction."""

from typing import Any


def audit(models: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for model in models:
        name = model.get("model_name", "unknown")
        trains_on_own_click_logs = model.get("trains_on_own_click_logs", False)
        applies_exposure_bias_correction = model.get("applies_exposure_bias_correction", False)
        top_item_share_of_impressions = model.get("top_decile_item_share_of_impressions", 0.0)
        retrain_frequency_days = model.get("retrain_frequency_days", 30)

        if not trains_on_own_click_logs or applies_exposure_bias_correction:
            continue

        if top_item_share_of_impressions >= 0.6 and retrain_frequency_days <= 7:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} retrains every {retrain_frequency_days} days on its own uncorrected "
                    f"click logs, and the top decile of items already capture "
                    f"{top_item_share_of_impressions:.0%} of impressions, a feedback loop that "
                    "will keep compounding popularity bias."
                ),
            })
        elif top_item_share_of_impressions >= 0.6:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} retrains on its own uncorrected click logs, and the top decile of "
                    f"items already capture {top_item_share_of_impressions:.0%} of impressions."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} retrains on its own click logs with no exposure bias correction."
                ),
            })
    return findings
