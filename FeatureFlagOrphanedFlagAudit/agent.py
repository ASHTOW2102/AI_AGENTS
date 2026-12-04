"""Flags feature flags defined in the flag management system with no matching reference found anywhere in the codebase."""
from typing import Any


def audit(flag: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if flag.get("codebase_reference_count", 0) == 0:
        findings.append({"severity": "low", "issue": "Flag has no references in the codebase and may be orphaned."})
    return findings
