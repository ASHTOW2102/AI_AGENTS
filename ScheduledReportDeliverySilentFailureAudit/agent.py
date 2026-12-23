"""Audit scheduled report delivery jobs for silent failures that leave a report run marked successful."""
from typing import Any


def audit(runs: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for run in runs:
        name = run.get("name", "<unknown>")
        marked_successful = run.get("marked_successful", False)
        recipients_notified = run.get("recipients_notified", 0)
        expected_recipients = run.get("expected_recipients", 0)

        if marked_successful and expected_recipients > 0 and recipients_notified == 0:
            findings.append({
                "severity": "high",
                "issue": f"Report run '{name}' is marked successful but notified 0 of {expected_recipients} expected recipients.",
            })
        elif marked_successful and expected_recipients > 0 and recipients_notified < expected_recipients:
            findings.append({
                "severity": "medium",
                "issue": f"Report run '{name}' is marked successful but only notified {recipients_notified} of {expected_recipients} recipients.",
            })
    return findings
