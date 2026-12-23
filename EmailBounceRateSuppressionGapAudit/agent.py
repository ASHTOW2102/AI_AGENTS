"""Audit outbound email sending lists for hard-bounced addresses missing suppression."""
from typing import Any


def audit(campaigns: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for c in campaigns:
        name = c.get("name", "<unknown>")
        hard_bounce_rate_pct = c.get("hard_bounce_rate_pct", 0)
        auto_suppresses_hard_bounces = c.get("auto_suppresses_hard_bounces", False)

        if not auto_suppresses_hard_bounces and hard_bounce_rate_pct >= 5:
            findings.append({
                "severity": "high",
                "issue": f"Campaign '{name}' has a {hard_bounce_rate_pct}% hard-bounce rate with no auto-suppression, risking sender reputation damage.",
            })
        elif not auto_suppresses_hard_bounces and hard_bounce_rate_pct >= 2:
            findings.append({
                "severity": "medium",
                "issue": f"Campaign '{name}' has a {hard_bounce_rate_pct}% hard-bounce rate with no auto-suppression.",
            })
    return findings
