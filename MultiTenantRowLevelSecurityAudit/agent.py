"""Flags multi-tenant database tables without row-level security policies, risking cross-tenant data leakage."""
from typing import Any


def audit(table: dict) -> list[dict[str, str]]:
    findings = []
    if table.get("multi_tenant") and not table.get("row_level_security_enabled"):
        findings.append({"severity": "critical", "issue": f"Multi-tenant table '{table.get('name', '?')}' has no row-level security policy."})
    if table.get("row_level_security_enabled") and not table.get("policy_covers_all_operations"):
        findings.append({"severity": "medium", "issue": "Row-level security policy does not cover all operations (select/insert/update/delete)."})
    return findings
