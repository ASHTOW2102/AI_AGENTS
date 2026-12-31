"""Flags API clients retrying permanent errors with the same logic used for transient ones."""

from typing import Any


def audit(clients: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for client in clients:
        name = client.get("client_name", "unknown")
        distinguishes_error_classes = client.get("distinguishes_transient_from_permanent_errors", False)
        retries_on_4xx = client.get("retries_on_4xx_responses", False)
        retry_attempts_wasted_percent = client.get("retry_attempts_wasted_on_permanent_errors_percent", 0.0)

        if distinguishes_error_classes or not retries_on_4xx:
            continue

        if retry_attempts_wasted_percent >= 20:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} retries 4xx permanent errors with the same logic as transient "
                    f"ones, wasting an estimated {retry_attempts_wasted_percent:.0f}% of its "
                    "retry budget on requests that will never succeed."
                ),
            })
        elif retry_attempts_wasted_percent > 0:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} retries 4xx permanent errors with the same logic as transient "
                    "ones, wasting retry budget."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} retries 4xx responses without distinguishing permanent from "
                    "transient errors."
                ),
            })
    return findings
