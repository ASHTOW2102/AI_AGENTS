"""Audit cloud service accounts for grants that reach across project boundaries into unrelated projects."""
from typing import Any


def audit(accounts: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for acct in accounts:
        name = acct.get("name", "<unknown>")
        home_project = acct.get("home_project", "<unknown>")
        granted_projects = acct.get("granted_projects", [])
        has_admin_role_elsewhere = acct.get("has_admin_role_elsewhere", False)

        cross_project = [p for p in granted_projects if p != home_project]
        if cross_project and has_admin_role_elsewhere:
            findings.append({
                "severity": "high",
                "issue": f"Service account '{name}' from project '{home_project}' has admin access in other projects: {cross_project}.",
            })
        elif cross_project:
            findings.append({
                "severity": "medium",
                "issue": f"Service account '{name}' from project '{home_project}' has access in other projects: {cross_project}.",
            })
    return findings
