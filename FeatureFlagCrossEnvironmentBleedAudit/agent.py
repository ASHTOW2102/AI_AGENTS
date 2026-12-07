"""Flags feature flags configured in a shared flag management project with no environment key scoping, risking a change meant for staging accidentally applying to production."""
from typing import Any


def audit(flag: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if flag.get("shared_across_environments") and not flag.get("environment_key_scoped"):
        findings.append({"severity": "high", "issue": "Flag is shared across environments with no environment key scoping, risking cross-environment bleed."})
    return findings
