"""Audit batch data pipelines for late-arriving records that get silently excluded from already-closed windows."""
from typing import Any


def audit(pipelines: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for p in pipelines:
        name = p.get("name", "<unknown>")
        handles_late_arrivals = p.get("handles_late_arrivals", False)
        late_record_rate_pct = p.get("late_record_rate_pct", 0)
        feeds_billing = p.get("feeds_billing", False)

        if not handles_late_arrivals and feeds_billing and late_record_rate_pct > 0:
            findings.append({
                "severity": "high",
                "issue": f"Billing pipeline '{name}' silently drops {late_record_rate_pct}% late-arriving records instead of reprocessing the window.",
            })
        elif not handles_late_arrivals and late_record_rate_pct >= 1:
            findings.append({
                "severity": "medium",
                "issue": f"Pipeline '{name}' silently drops {late_record_rate_pct}% late-arriving records.",
            })
    return findings
