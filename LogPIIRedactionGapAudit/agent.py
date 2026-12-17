"""Audit log fields for missing PII redaction."""
from typing import Any

PII_FIELD_HINTS = {"email", "ssn", "phone", "address", "credit_card", "password"}


def audit(log_fields: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for field in log_fields:
        field_name = field.get("field_name", "<unknown>")
        is_redacted = field.get("is_redacted", False)
        log_name = field.get("log_name", "<unknown>")

        lowered = field_name.lower()
        is_pii = any(hint in lowered for hint in PII_FIELD_HINTS)

        if is_pii and not is_redacted:
            severity = "high" if "password" in lowered or "ssn" in lowered or "credit_card" in lowered else "medium"
            findings.append({
                "severity": severity,
                "issue": f"Log '{log_name}' writes field '{field_name}' without redaction.",
            })
    return findings
