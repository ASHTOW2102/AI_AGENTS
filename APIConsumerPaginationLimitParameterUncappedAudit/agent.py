"""Flags paginated endpoints with a caller-controlled page size and no server-enforced cap."""

from typing import Any


def audit(endpoints: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for endpoint in endpoints:
        name = endpoint.get("endpoint_name", "unknown")
        caller_controls_page_size = endpoint.get("caller_controls_page_size", False)
        has_server_enforced_max = endpoint.get("has_server_enforced_max_page_size", False)
        is_publicly_reachable = endpoint.get("is_publicly_reachable", False)
        backing_table_row_count = endpoint.get("backing_table_row_count", 0)

        if not caller_controls_page_size or has_server_enforced_max:
            continue

        if is_publicly_reachable and backing_table_row_count > 1_000_000:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} is publicly reachable and lets the caller set an uncapped page "
                    f"size against a table of {backing_table_row_count} rows, enabling a "
                    "single request to exhaust server memory."
                ),
            })
        elif is_publicly_reachable:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} is publicly reachable and lets the caller set an uncapped page "
                    "size with no server-enforced maximum."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} lets the caller set an uncapped page size with no server-enforced "
                    "maximum."
                ),
            })
    return findings
