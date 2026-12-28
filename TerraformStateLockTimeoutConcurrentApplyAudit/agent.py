"""Flags Terraform pipelines whose state lock timeout is shorter than typical apply duration."""

from typing import Any


def audit(pipelines: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for pipeline in pipelines:
        name = pipeline.get("pipeline_name", "unknown")
        lock_timeout_seconds = pipeline.get("lock_timeout_seconds", 0)
        p99_apply_duration_seconds = pipeline.get("p99_apply_duration_seconds", 0)
        allows_concurrent_triggers = pipeline.get("allows_concurrent_pipeline_triggers", False)
        manages_production = pipeline.get("manages_production", False)

        if lock_timeout_seconds >= p99_apply_duration_seconds:
            continue

        if allows_concurrent_triggers and manages_production:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} has a {lock_timeout_seconds}s lock timeout shorter than its "
                    f"{p99_apply_duration_seconds}s p99 apply duration, allows concurrent "
                    "triggers, and manages production state."
                ),
            })
        elif allows_concurrent_triggers:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} has a {lock_timeout_seconds}s lock timeout shorter than its "
                    f"{p99_apply_duration_seconds}s p99 apply duration and allows concurrent "
                    "triggers."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} has a {lock_timeout_seconds}s lock timeout shorter than its "
                    f"{p99_apply_duration_seconds}s p99 apply duration."
                ),
            })
    return findings
