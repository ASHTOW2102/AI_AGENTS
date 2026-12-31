"""Flags recorded support screen-share sessions lacking explicit customer consent."""

from typing import Any


def audit(sessions: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for session in sessions:
        name = session.get("session_id", "unknown")
        was_recorded = session.get("was_recorded", False)
        explicit_consent_obtained = session.get("explicit_consent_obtained", False)
        customer_screen_shared_sensitive_data = session.get("customer_screen_shared_sensitive_data", False)
        recording_retained_long_term = session.get("recording_retained_long_term", False)

        if not was_recorded or explicit_consent_obtained:
            continue

        if customer_screen_shared_sensitive_data and recording_retained_long_term:
            findings.append({
                "severity": "high",
                "issue": (
                    f"Session {name} was recorded without explicit consent, the customer's "
                    "screen showed sensitive data, and the recording is retained long-term."
                ),
            })
        elif recording_retained_long_term:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"Session {name} was recorded without explicit consent and is retained "
                    "long-term."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"Session {name} was recorded without explicit customer consent."
                ),
            })
    return findings
