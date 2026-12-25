"""Audit bulk data import jobs for row-level failures that are swallowed instead of surfaced."""
from typing import Any


def audit(jobs: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for job in jobs:
        name = job.get("name", "<unknown>")
        failed_rows = job.get("failed_rows", 0)
        total_rows = job.get("total_rows", 1)
        reports_failed_rows_to_user = job.get("reports_failed_rows_to_user", False)
        marked_successful = job.get("marked_successful", False)

        failure_rate = failed_rows / total_rows if total_rows else 0
        if marked_successful and not reports_failed_rows_to_user and failed_rows > 0:
            findings.append({
                "severity": "high",
                "issue": f"Import '{name}' is marked successful but silently dropped {failed_rows} of {total_rows} rows.",
            })
        elif not reports_failed_rows_to_user and failure_rate >= 0.01:
            findings.append({
                "severity": "medium",
                "issue": f"Import '{name}' dropped {failed_rows} of {total_rows} rows without reporting them to the user.",
            })
    return findings
