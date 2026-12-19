"""Audit load-test jobs for unmarked synthetic data writes."""
from typing import Any


def audit(load_tests: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for test in load_tests:
        name = test.get("name", "<unknown>")
        writes_to_production = test.get("writes_to_production", False)
        marks_records_as_synthetic = test.get("marks_records_as_synthetic", False)
        records_written = test.get("records_written", 0)

        if writes_to_production and not marks_records_as_synthetic and records_written > 0:
            severity = "high" if records_written >= 10000 else "medium"
            findings.append({
                "severity": severity,
                "issue": f"Load test '{name}' wrote {records_written} unmarked synthetic records to production.",
            })
    return findings
