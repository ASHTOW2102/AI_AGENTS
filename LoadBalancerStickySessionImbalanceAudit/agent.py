"""Audit load balancer sticky-session distribution for backends receiving a disproportionate share of long-lived sessions."""
from typing import Any


def audit(backends: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for b in backends:
        name = b.get("name", "<unknown>")
        session_share_pct = b.get("session_share_pct", 0)
        fleet_average_share_pct = b.get("fleet_average_share_pct", 0)
        uses_sticky_sessions = b.get("uses_sticky_sessions", False)

        if uses_sticky_sessions and fleet_average_share_pct > 0 and session_share_pct >= fleet_average_share_pct * 3:
            findings.append({
                "severity": "high",
                "issue": f"Backend '{name}' holds {session_share_pct}% of sticky sessions, 3x the fleet average of {fleet_average_share_pct}%.",
            })
        elif uses_sticky_sessions and fleet_average_share_pct > 0 and session_share_pct >= fleet_average_share_pct * 1.5:
            findings.append({
                "severity": "medium",
                "issue": f"Backend '{name}' holds {session_share_pct}% of sticky sessions, above the fleet average of {fleet_average_share_pct}%.",
            })
    return findings
