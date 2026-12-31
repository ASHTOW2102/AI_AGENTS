"""Flags export jobs decompressing archives with no size or compression ratio limit."""

from typing import Any


def audit(jobs: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for job in jobs:
        name = job.get("job_name", "unknown")
        decompresses_external_archives = job.get("decompresses_external_archives", False)
        has_size_limit = job.get("has_decompressed_size_limit", False)
        has_ratio_limit = job.get("has_compression_ratio_limit", False)
        archive_source_is_untrusted = job.get("archive_source_is_untrusted", False)

        if not decompresses_external_archives or has_size_limit or has_ratio_limit:
            continue

        if archive_source_is_untrusted:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} decompresses archives from an untrusted source with no size or "
                    "compression ratio limit, exposed to a compression-bomb resource exhaustion."
                ),
            })
        else:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} decompresses archives with no size or compression ratio limit."
                ),
            })
    return findings
