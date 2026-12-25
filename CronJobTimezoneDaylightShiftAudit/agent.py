"""Audit scheduled cron jobs defined in local time for daylight-saving shift risk."""
from typing import Any


def audit(jobs: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for job in jobs:
        name = job.get("name", "<unknown>")
        uses_local_timezone = job.get("uses_local_timezone", False)
        observes_dst = job.get("observes_dst", False)
        is_business_critical = job.get("is_business_critical", False)

        if uses_local_timezone and observes_dst and is_business_critical:
            findings.append({
                "severity": "high",
                "issue": f"Business-critical job '{name}' is scheduled in a DST-observing local timezone, risking a silent hour shift twice a year.",
            })
        elif uses_local_timezone and observes_dst:
            findings.append({
                "severity": "medium",
                "issue": f"Job '{name}' is scheduled in a DST-observing local timezone, risking a silent hour shift twice a year.",
            })
    return findings
