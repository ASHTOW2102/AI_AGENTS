"""Audit scheduled certificate renewal jobs for missing rollback plans."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("renewal_is_fully_automated", False)
        flag_b = item.get("no_rollback_to_prior_cert_defined", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Certificate renewal '{name}' is fully automated with no rollback plan to the prior certificate.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Certificate renewal '{name}' is fully automated.",
            })
    return findings
