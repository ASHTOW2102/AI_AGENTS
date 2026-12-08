"""Flags application startup/error logging that prints the full database connection string including credentials in plaintext when a connection attempt fails."""
from typing import Any


def audit(logging_config: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if logging_config.get("logs_connection_string_on_error") and not logging_config.get("credentials_redacted_in_logs"):
        findings.append({"severity": "high", "issue": "Connection failures log the full connection string with credentials in plaintext."})
    return findings
