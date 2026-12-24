"""Audit database migrations for ones with no tested rollback path before being applied to production."""
from typing import Any


def audit(migrations: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for mig in migrations:
        name = mig.get("name", "<unknown>")
        rollback_tested = mig.get("rollback_tested", False)
        is_destructive = mig.get("is_destructive", False)
        applied_to_production = mig.get("applied_to_production", False)

        if applied_to_production and is_destructive and not rollback_tested:
            findings.append({
                "severity": "high",
                "issue": f"Destructive migration '{name}' was applied to production with no tested rollback path.",
            })
        elif applied_to_production and not rollback_tested:
            findings.append({
                "severity": "medium",
                "issue": f"Migration '{name}' was applied to production with no tested rollback path.",
            })
    return findings
