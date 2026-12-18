"""Audit image pipelines for missing decompression-bomb guards."""
from typing import Any


def audit(pipelines: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for pipeline in pipelines:
        name = pipeline.get("name", "<unknown>")
        has_decompressed_size_limit = pipeline.get("has_decompressed_size_limit", False)
        accepts_untrusted_uploads = pipeline.get("accepts_untrusted_uploads", False)

        if accepts_untrusted_uploads and not has_decompressed_size_limit:
            findings.append({
                "severity": "high",
                "issue": f"Pipeline '{name}' processes untrusted uploads with no decompressed-size limit.",
            })
        elif not has_decompressed_size_limit:
            findings.append({
                "severity": "medium",
                "issue": f"Pipeline '{name}' has no decompressed-size limit.",
            })
    return findings
