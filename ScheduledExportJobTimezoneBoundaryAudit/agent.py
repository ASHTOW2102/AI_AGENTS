"""Audit scheduled daily/weekly export jobs for day-boundary calculations done in the wrong timezone, splitting a single business day's data across two files."""
from typing import Any


def audit(jobs: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for job in jobs:
        name = job.get("name", "<unknown>")
        boundary_timezone = job.get("boundary_timezone", "UTC")
        business_timezone = job.get("business_timezone", "UTC")
        feeds_financial_reporting = job.get("feeds_financial_reporting", False)

        if boundary_timezone != business_timezone and feeds_financial_reporting:
            findings.append({
                "severity": "high",
                "issue": f"Export '{name}' feeds financial reporting but computes day boundaries in '{boundary_timezone}' while the business operates in '{business_timezone}'.",
            })
        elif boundary_timezone != business_timezone:
            findings.append({
                "severity": "medium",
                "issue": f"Export '{name}' computes day boundaries in '{boundary_timezone}' while the business operates in '{business_timezone}'.",
            })
    return findings
