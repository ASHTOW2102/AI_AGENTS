"""Audit database query traces for N+1 query patterns triggered by list-rendering code paths."""
from typing import Any


def audit(traces: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for trace in traces:
        endpoint = trace.get("endpoint", "<unknown>")
        query_count = trace.get("query_count", 0)
        result_row_count = trace.get("result_row_count", 0)
        uses_eager_loading = trace.get("uses_eager_loading", False)

        if not uses_eager_loading and result_row_count > 0 and query_count >= result_row_count:
            findings.append({
                "severity": "high",
                "issue": f"Endpoint '{endpoint}' issued {query_count} queries for {result_row_count} rows, a classic N+1 pattern.",
            })
        elif not uses_eager_loading and result_row_count > 0 and query_count >= result_row_count * 0.5:
            findings.append({
                "severity": "medium",
                "issue": f"Endpoint '{endpoint}' issued {query_count} queries for {result_row_count} rows, approaching an N+1 pattern.",
            })
    return findings
