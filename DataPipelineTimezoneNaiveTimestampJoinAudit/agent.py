"""Flags pipeline joins between a timezone-naive timestamp source and a timezone-aware one."""

from typing import Any


def audit(joins: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for join in joins:
        name = join.get("join_name", "unknown")
        left_is_timezone_naive = join.get("left_source_timezone_naive", False)
        right_is_timezone_naive = join.get("right_source_timezone_naive", False)
        join_key_includes_time = join.get("join_key_includes_time_component", False)
        feeds_financial_reporting = join.get("feeds_financial_reporting", False)

        if left_is_timezone_naive == right_is_timezone_naive or not join_key_includes_time:
            continue

        if feeds_financial_reporting:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} joins a timezone-naive timestamp source against a "
                    "timezone-aware one on a time-inclusive key, feeding financial reporting "
                    "with rows silently misaligned by the UTC offset."
                ),
            })
        else:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} joins a timezone-naive timestamp source against a "
                    "timezone-aware one on a time-inclusive key."
                ),
            })
    return findings
