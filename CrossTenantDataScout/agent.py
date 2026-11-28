"""Flags queries against multi-tenant tables that do not filter by tenant ID, risking one tenant reading or modifying another's data."""
from typing import Any


def audit(query: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if query.get("is_multi_tenant_table") and not query.get("filters_by_tenant_id"):
        findings.append({"severity": "high", "issue": "Query against a multi-tenant table does not filter by tenant ID."})
    return findings
