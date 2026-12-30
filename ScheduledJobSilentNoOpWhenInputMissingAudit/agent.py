"""Flags scheduled jobs that report success when their expected input is actually missing."""

from typing import Any


def audit(jobs: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for job in jobs:
        name = job.get("job_name", "unknown")
        exits_success_on_missing_input = job.get("exits_success_on_missing_input", False)
        consecutive_missing_input_runs = job.get("consecutive_missing_input_runs", 0)
        downstream_consumers_count = job.get("downstream_consumer_count", 0)

        if not exits_success_on_missing_input:
            continue

        if consecutive_missing_input_runs >= 3 and downstream_consumers_count > 0:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} has reported success for {consecutive_missing_input_runs} "
                    f"consecutive runs despite missing input, feeding {downstream_consumers_count} "
                    "downstream consumers with silently stale or absent data."
                ),
            })
        elif consecutive_missing_input_runs >= 1:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} reported success despite missing input on "
                    f"{consecutive_missing_input_runs} recent run(s)."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} is designed to exit with success even when its expected input is "
                    "missing, a latent risk even though no occurrence has been observed yet."
                ),
            })
    return findings
