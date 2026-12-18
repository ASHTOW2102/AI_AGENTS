"""Audit logs for leaked database connection strings."""
from typing import Any


def audit(log_statements: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for statement in log_statements:
        location = statement.get("location", "<unknown>")
        logs_connection_string = statement.get("logs_connection_string", False)
        connection_string_has_credentials = statement.get("connection_string_has_credentials", False)

        if logs_connection_string and connection_string_has_credentials:
            findings.append({
                "severity": "high",
                "issue": f"'{location}' logs a database connection string that includes credentials.",
            })
        elif logs_connection_string:
            findings.append({
                "severity": "medium",
                "issue": f"'{location}' logs a full database connection string.",
            })
    return findings
