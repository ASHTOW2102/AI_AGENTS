"""Flags paginated clients vulnerable to a cursor expiring before a large iteration finishes."""

from typing import Any


def audit(iterations: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for iteration in iterations:
        name = iteration.get("client_name", "unknown")
        cursor_ttl_minutes = iteration.get("cursor_ttl_minutes", 0)
        p99_full_iteration_minutes = iteration.get("p99_full_iteration_minutes", 0)
        treats_cursor_rejection_as_end_of_data = iteration.get("treats_cursor_rejection_as_end_of_data", False)
        result_feeds_billing_or_compliance = iteration.get("result_feeds_billing_or_compliance", False)

        if cursor_ttl_minutes == 0 or cursor_ttl_minutes >= p99_full_iteration_minutes:
            continue

        if treats_cursor_rejection_as_end_of_data and result_feeds_billing_or_compliance:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name}'s cursor expires after {cursor_ttl_minutes}m but iteration can "
                    f"take {p99_full_iteration_minutes}m, and a rejected cursor is treated as "
                    "end-of-data, silently truncating a dataset feeding billing or compliance."
                ),
            })
        elif treats_cursor_rejection_as_end_of_data:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name}'s cursor expires after {cursor_ttl_minutes}m but iteration can "
                    f"take {p99_full_iteration_minutes}m, and a rejected cursor is treated as "
                    "end-of-data."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name}'s cursor TTL ({cursor_ttl_minutes}m) can expire before the p99 "
                    f"full iteration time ({p99_full_iteration_minutes}m)."
                ),
            })
    return findings
