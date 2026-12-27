"""Flags new derived pipeline columns added without a backfill for pre-existing historical rows."""

from typing import Any


def audit(schema_changes: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for change in schema_changes:
        name = change.get("table_name", "unknown")
        column = change.get("new_column_name", "")
        is_derived = change.get("is_derived_column", False)
        backfilled = change.get("historical_rows_backfilled", False)
        historical_row_count = change.get("historical_row_count", 0)
        used_in_aggregate_queries = change.get("used_in_aggregate_queries", False)

        if not is_derived or backfilled or historical_row_count == 0:
            continue

        if used_in_aggregate_queries:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name}.{column} is a new derived column used in aggregate queries, but "
                    f"{historical_row_count} historical rows were never backfilled, silently "
                    "skewing averages and sums that include old data."
                ),
            })
        elif historical_row_count > 100_000:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name}.{column} is a new derived column with {historical_row_count} "
                    "historical rows left unbackfilled."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name}.{column} is a new derived column with "
                    f"{historical_row_count} historical rows left unbackfilled."
                ),
            })
    return findings
