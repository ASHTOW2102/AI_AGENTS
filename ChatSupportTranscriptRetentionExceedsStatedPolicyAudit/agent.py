"""Flags support chat transcripts retained past the company's own stated retention policy."""

from typing import Any


def audit(transcripts: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for transcript in transcripts:
        name = transcript.get("transcript_batch_id", "unknown")
        age_days = transcript.get("age_days", 0)
        stated_retention_days = transcript.get("stated_retention_policy_days", 0)
        contains_pii = transcript.get("contains_pii", False)
        record_count = transcript.get("record_count", 0)

        if stated_retention_days == 0 or age_days <= stated_retention_days:
            continue

        overage_days = age_days - stated_retention_days

        if contains_pii and record_count > 1000:
            findings.append({
                "severity": "high",
                "issue": (
                    f"Batch {name} holds {record_count} PII-containing transcripts "
                    f"{overage_days} days past the stated {stated_retention_days}-day "
                    "retention policy."
                ),
            })
        elif contains_pii:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"Batch {name} holds PII-containing transcripts {overage_days} days past "
                    f"the stated {stated_retention_days}-day retention policy."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"Batch {name} is retained {overage_days} days past the stated "
                    f"{stated_retention_days}-day retention policy."
                ),
            })
    return findings
