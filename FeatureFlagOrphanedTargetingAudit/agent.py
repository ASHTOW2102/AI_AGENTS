"""Audit feature flags for targeting rules on removed segments."""
from typing import Any


def audit(flags: list[dict[str, Any]], existing_segments: set[str]) -> list[dict[str, str]]:
    findings = []
    for flag in flags:
        name = flag.get("name", "<unknown>")
        targeted_segments = flag.get("targeted_segments", [])
        is_active = flag.get("is_active", False)

        missing = [segment for segment in targeted_segments if segment not in existing_segments]
        if missing and is_active:
            findings.append({
                "severity": "high",
                "issue": f"Active flag '{name}' targets removed segment(s): {', '.join(missing)}.",
            })
        elif missing:
            findings.append({
                "severity": "medium",
                "issue": f"Flag '{name}' targets removed segment(s): {', '.join(missing)}.",
            })
    return findings
