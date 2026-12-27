"""Flags SAML SSO integrations vulnerable to assertion replay due to a wide window or no ID tracking."""

from typing import Any


def audit(integrations: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for integ in integrations:
        name = integ.get("integration_name", "unknown")
        tracks_assertion_ids = integ.get("tracks_assertion_ids", False)
        replay_window_seconds = integ.get("replay_window_seconds", 0)
        is_production = integ.get("is_production", False)

        if not tracks_assertion_ids and is_production:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} does not track consumed SAML assertion IDs in production, "
                    "so a captured assertion can be replayed to authenticate again."
                ),
            })
        elif tracks_assertion_ids and replay_window_seconds > 300 and is_production:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} tracks assertion IDs but allows a {replay_window_seconds}s "
                    "replay window in production, wider than necessary for clock skew."
                ),
            })
        elif not tracks_assertion_ids:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} does not track consumed SAML assertion IDs outside production."
                ),
            })
    return findings
