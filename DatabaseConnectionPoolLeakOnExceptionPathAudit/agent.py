"""Flags database access code paths that leak a pooled connection on an exception path."""

from typing import Any


def audit(code_paths: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for path in code_paths:
        name = path.get("function_name", "unknown")
        releases_connection_on_exception = path.get("releases_connection_on_exception", False)
        pool_size = path.get("connection_pool_size", 0)
        call_frequency_per_minute = path.get("call_frequency_per_minute", 0)
        recent_error_rate_percent = path.get("recent_error_rate_percent", 0.0)

        if releases_connection_on_exception:
            continue

        if recent_error_rate_percent > 0 and call_frequency_per_minute > 0:
            leaks_per_minute = call_frequency_per_minute * (recent_error_rate_percent / 100)
            minutes_to_exhaust = pool_size / leaks_per_minute if leaks_per_minute > 0 else float("inf")

            if minutes_to_exhaust < 60:
                findings.append({
                    "severity": "high",
                    "issue": (
                        f"{name} leaks a pooled connection on its exception path and, at the "
                        f"current {recent_error_rate_percent:.1f}% error rate, would exhaust "
                        f"the {pool_size}-connection pool in under an hour."
                    ),
                })
            elif minutes_to_exhaust < 1440:
                findings.append({
                    "severity": "medium",
                    "issue": (
                        f"{name} leaks a pooled connection on its exception path, projected "
                        "to exhaust the pool within a day at the current error rate."
                    ),
                })
            else:
                findings.append({
                    "severity": "low",
                    "issue": (
                        f"{name} leaks a pooled connection on its exception path, though "
                        "exhaustion at the current rate would take over a day."
                    ),
                })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} does not release its pooled connection on an exception path, "
                    "though no recent errors have triggered it."
                ),
            })
    return findings
