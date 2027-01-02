"""Audit data export APIs that cap row count but not response payload size."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("caps_rows_not_response_bytes", False)
        flag_b = item.get("rows_can_contain_large_blob_fields", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Export API '{name}' caps rows not bytes and rows can contain large blob fields.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Export API '{name}' caps rows not bytes.",
            })
    return findings
