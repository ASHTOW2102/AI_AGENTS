"""Flags free-trial signups where one payment card or device is reused across many accounts quickly."""

from typing import Any


def audit(signup_clusters: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for cluster in signup_clusters:
        name = cluster.get("cluster_id", "unknown")
        distinct_account_count = cluster.get("distinct_account_count", 0)
        shared_identifier_type = cluster.get("shared_identifier_type", "")
        window_hours = cluster.get("signup_window_hours", 0)
        all_still_in_trial = cluster.get("all_accounts_still_in_trial", False)

        if distinct_account_count < 3:
            continue

        if shared_identifier_type == "payment_card" and window_hours <= 24:
            findings.append({
                "severity": "high",
                "issue": (
                    f"Cluster {name} has {distinct_account_count} distinct accounts sharing "
                    f"the same payment card, all signed up within {window_hours}h, consistent "
                    "with trial abuse."
                ),
            })
        elif shared_identifier_type == "payment_card":
            findings.append({
                "severity": "medium",
                "issue": (
                    f"Cluster {name} has {distinct_account_count} distinct accounts sharing "
                    "the same payment card."
                ),
            })
        elif all_still_in_trial:
            findings.append({
                "severity": "low",
                "issue": (
                    f"Cluster {name} has {distinct_account_count} distinct accounts sharing a "
                    f"{shared_identifier_type}, all still in their trial period."
                ),
            })
    return findings
