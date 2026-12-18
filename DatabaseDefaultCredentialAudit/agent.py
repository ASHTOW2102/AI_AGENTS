"""Audit database instances for vendor-default credentials."""
from typing import Any

DEFAULT_CREDENTIAL_PAIRS = {("admin", "admin"), ("root", "root"), ("sa", "sa"), ("postgres", "postgres")}


def audit(databases: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for database in databases:
        name = database.get("name", "<unknown>")
        username = database.get("username", "")
        password = database.get("password", "")
        is_internet_facing = database.get("is_internet_facing", False)

        if (username, password) in DEFAULT_CREDENTIAL_PAIRS:
            severity = "high" if is_internet_facing else "medium"
            findings.append({
                "severity": severity,
                "issue": f"Database '{name}' uses vendor-default credentials.",
            })
    return findings
