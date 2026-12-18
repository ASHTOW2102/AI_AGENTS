"""Audit batch jobs for masking partial item-level failures."""
from typing import Any


def audit(batch_runs: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for run in batch_runs:
        name = run.get("name", "<unknown>")
        reports_overall_status_only = run.get("reports_overall_status_only", False)
        failed_item_count = run.get("failed_item_count", 0)
        total_item_count = run.get("total_item_count", 1)

        if reports_overall_status_only and failed_item_count > 0:
            failure_ratio = failed_item_count / total_item_count if total_item_count else 0
            severity = "high" if failure_ratio >= 0.1 else "medium"
            findings.append({
                "severity": severity,
                "issue": f"Batch job '{name}' reported success while {failed_item_count}/{total_item_count} items failed.",
            })
    return findings
