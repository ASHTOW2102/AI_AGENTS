"""Flags password reset tokens that remain valid for reuse after first consumption."""

from typing import Any


def audit(reset_flows: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for flow in reset_flows:
        name = flow.get("flow_name", "unknown")
        invalidates_on_use = flow.get("invalidates_token_on_use", False)
        token_ttl_minutes = flow.get("token_ttl_minutes", 0)
        recent_reuse_attempts = flow.get("recent_reuse_attempts_detected", 0)

        if invalidates_on_use:
            continue

        if recent_reuse_attempts > 0:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} does not invalidate reset tokens on use and has "
                    f"{recent_reuse_attempts} detected reuse attempts in the wild."
                ),
            })
        elif token_ttl_minutes > 30:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} does not invalidate reset tokens on use and tokens stay valid "
                    f"for {token_ttl_minutes} minutes, widening the reuse window."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} does not invalidate reset tokens immediately on use."
                ),
            })
    return findings
