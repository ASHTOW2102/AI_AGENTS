"""Flags fixed-window rate limiters vulnerable to a boundary-straddling burst."""

from typing import Any


def audit(rate_limiters: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for limiter in rate_limiters:
        name = limiter.get("limiter_name", "unknown")
        uses_fixed_window = limiter.get("uses_fixed_window_algorithm", False)
        quota_per_window = limiter.get("quota_per_window", 0)
        protects_expensive_resource = limiter.get("protects_expensive_resource", False)
        observed_boundary_bursts = limiter.get("observed_boundary_straddling_bursts", 0)

        if not uses_fixed_window:
            continue

        if observed_boundary_bursts > 0 and protects_expensive_resource:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} uses a fixed-window counter with quota {quota_per_window} and has "
                    f"{observed_boundary_bursts} observed boundary-straddling bursts against an "
                    "expensive protected resource, effectively doubling the allowed burst rate."
                ),
            })
        elif protects_expensive_resource:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} uses a fixed-window counter with quota {quota_per_window} "
                    "protecting an expensive resource, vulnerable to a boundary-straddling burst."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} uses a fixed-window counter, vulnerable to a boundary-straddling "
                    "burst up to double its stated quota."
                ),
            })
    return findings
