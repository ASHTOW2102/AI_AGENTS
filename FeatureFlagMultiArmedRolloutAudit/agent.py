"""Flags multi-variant (A/B/n) flag rollouts with no statistical significance threshold configured, risking a premature winner call on noisy early data."""
from typing import Any


def audit(rollout: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if rollout.get("has_multiple_variants") and not rollout.get("significance_threshold_configured"):
        findings.append({"severity": "low", "issue": "Multi-variant rollout has no statistical significance threshold configured."})
    return findings
