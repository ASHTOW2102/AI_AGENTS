"""Flags repositories whose history contains a blob larger than the configured acceptable size with no Git LFS in use, permanently bloating every future clone."""
from typing import Any


def audit(repo: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    largest_blob = repo.get("largest_blob_size_mb", 0)
    max_acceptable = repo.get("max_acceptable_blob_mb", 0)
    if not repo.get("uses_lfs") and max_acceptable and largest_blob > max_acceptable:
        findings.append({"severity": "medium", "issue": f"History contains a {largest_blob}MB blob with no LFS in use, above the {max_acceptable}MB threshold."})
    return findings
