"""Flags dead-letter queues receiving messages with no alerting configured."""

from typing import Any


def audit(queues: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for queue in queues:
        name = queue.get("queue_name", "unknown")
        dlq_message_count = queue.get("dlq_message_count", 0)
        has_dlq_alert = queue.get("has_dlq_alert_configured", False)
        dlq_growth_rate_per_hour = queue.get("dlq_growth_rate_per_hour", 0)
        is_customer_facing = queue.get("is_customer_facing", False)

        if has_dlq_alert or dlq_message_count == 0:
            continue

        if dlq_growth_rate_per_hour > 0 and is_customer_facing:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name}'s dead-letter queue holds {dlq_message_count} messages and is "
                    f"growing at {dlq_growth_rate_per_hour}/hour on a customer-facing queue "
                    "with no alert configured."
                ),
            })
        elif dlq_growth_rate_per_hour > 0:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name}'s dead-letter queue holds {dlq_message_count} messages and is "
                    f"growing at {dlq_growth_rate_per_hour}/hour with no alert configured."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name}'s dead-letter queue holds {dlq_message_count} messages with no "
                    "alert configured, though growth has stalled."
                ),
            })
    return findings
