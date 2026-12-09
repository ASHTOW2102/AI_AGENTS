"""Flags S3 buckets with public-read or public-write ACLs that may expose sensitive data."""
from typing import Any


def audit(bucket: dict) -> list[dict[str, str]]:
    findings = []
    acl = bucket.get("acl", "")
    if acl in ("public-read", "public-read-write"):
        findings.append({"severity": "critical", "issue": f"Bucket ACL is '{acl}', exposing objects publicly."})
    if bucket.get("versioning_enabled") is False and bucket.get("contains_sensitive_data"):
        findings.append({"severity": "medium", "issue": "Sensitive bucket has versioning disabled, risking irreversible deletes."})
    return findings
