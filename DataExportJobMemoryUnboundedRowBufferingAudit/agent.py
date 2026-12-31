"""Flags export jobs that buffer the full result set in memory instead of streaming rows."""

from typing import Any


def audit(jobs: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for job in jobs:
        name = job.get("job_name", "unknown")
        streams_rows = job.get("streams_rows_instead_of_buffering", False)
        source_row_count = job.get("source_table_row_count", 0)
        average_row_size_bytes = job.get("average_row_size_bytes", 0)
        available_memory_mb = job.get("job_available_memory_mb", 512)

        if streams_rows:
            continue

        estimated_memory_mb = (source_row_count * average_row_size_bytes) / (1024 * 1024)

        if estimated_memory_mb >= available_memory_mb:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} buffers the full result set in memory, an estimated "
                    f"{estimated_memory_mb:.0f}MB against {available_memory_mb}MB available, "
                    "projected to crash with an out-of-memory error."
                ),
            })
        elif estimated_memory_mb >= available_memory_mb * 0.7:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} buffers the full result set in memory, an estimated "
                    f"{estimated_memory_mb:.0f}MB against {available_memory_mb}MB available."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} buffers the full result set in memory instead of streaming, "
                    "though current memory headroom is adequate."
                ),
            })
    return findings
