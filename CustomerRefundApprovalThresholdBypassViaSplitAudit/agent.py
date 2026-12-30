"""Flags refund requests split into smaller amounts to stay under the approval threshold."""

from typing import Any


def audit(refund_groups: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for group in refund_groups:
        name = group.get("customer_id", "unknown")
        transaction_count = group.get("split_transaction_count_same_day", 0)
        combined_amount = group.get("combined_amount", 0.0)
        approval_threshold = group.get("manager_approval_threshold", 0.0)
        each_transaction_under_threshold = group.get("each_transaction_under_threshold", False)
        same_agent_processed_all = group.get("same_agent_processed_all", False)

        if transaction_count < 2 or not each_transaction_under_threshold or combined_amount <= approval_threshold:
            continue

        if same_agent_processed_all:
            findings.append({
                "severity": "high",
                "issue": (
                    f"Customer {name} received {transaction_count} refunds totaling "
                    f"${combined_amount:.2f}, each kept under the ${approval_threshold:.2f} "
                    "approval threshold, all processed by the same agent."
                ),
            })
        else:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"Customer {name} received {transaction_count} refunds totaling "
                    f"${combined_amount:.2f}, each kept under the ${approval_threshold:.2f} "
                    "approval threshold."
                ),
            })
    return findings
