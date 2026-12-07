"""Flags domains whose SPF record does not include the mail server host referenced by their MX records, causing legitimate mail to fail SPF alignment checks."""
from typing import Any


def audit(domain: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    mx_host = domain.get("mx_host")
    spf_includes = domain.get("spf_includes", [])
    if mx_host and mx_host not in spf_includes:
        findings.append({"severity": "medium", "issue": f"MX host '{mx_host}' is not covered by the SPF record, risking legitimate mail failing SPF checks."})
    return findings
