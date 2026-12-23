"""Audit feature-flag kill switches for whether they have ever actually been exercised."""
from typing import Any


def audit(flags: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for flag in flags:
        name = flag.get("name", "<unknown>")
        is_kill_switch = flag.get("is_kill_switch", False)
        ever_toggled_off = flag.get("ever_toggled_off", False)
        protects_critical_path = flag.get("protects_critical_path", False)

        if is_kill_switch and protects_critical_path and not ever_toggled_off:
            findings.append({
                "severity": "high",
                "issue": f"Kill switch '{name}' protects a critical path but has never been toggled off, so it is untested.",
            })
        elif is_kill_switch and not ever_toggled_off:
            findings.append({
                "severity": "medium",
                "issue": f"Kill switch '{name}' has never been toggled off, so it is untested.",
            })
    return findings
