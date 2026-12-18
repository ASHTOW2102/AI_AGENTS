"""Audit metrics for high-cardinality label explosion risk."""
from typing import Any

HIGH_CARDINALITY_HINTS = {"user_id", "request_id", "session_id", "email", "ip_address"}


def audit(metrics: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for metric in metrics:
        name = metric.get("name", "<unknown>")
        labels = set(metric.get("labels", []))
        series_count = metric.get("estimated_series_count", 0)

        risky_labels = labels & HIGH_CARDINALITY_HINTS
        if risky_labels and series_count > 100000:
            findings.append({
                "severity": "high",
                "issue": f"Metric '{name}' uses high-cardinality label(s) {sorted(risky_labels)} with ~{series_count} series.",
            })
        elif risky_labels:
            findings.append({
                "severity": "medium",
                "issue": f"Metric '{name}' uses high-cardinality label(s) {sorted(risky_labels)}.",
            })
    return findings
