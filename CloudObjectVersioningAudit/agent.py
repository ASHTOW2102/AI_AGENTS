"""Flags cloud storage buckets holding critical data with object versioning disabled, risking unrecoverable overwrite or deletion."""
from typing import Any


def audit(bucket: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if bucket.get("holds_critical_data") and not bucket.get("versioning_enabled"):
        findings.append({"severity": "medium", "issue": "Bucket holds critical data with object versioning disabled."})
    return findings
