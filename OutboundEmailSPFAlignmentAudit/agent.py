"""Audit sending domains for SPF alignment with actual mail services used."""
from typing import Any


def audit(domains: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for domain in domains:
        name = domain.get("name", "<unknown>")
        spf_includes_active_senders = domain.get("spf_includes_active_senders", True)
        has_dmarc_enforcement = domain.get("has_dmarc_enforcement", False)

        if not spf_includes_active_senders and has_dmarc_enforcement:
            findings.append({
                "severity": "high",
                "issue": f"Domain '{name}' has an incomplete SPF record that will cause DMARC-enforced mail to fail.",
            })
        elif not spf_includes_active_senders:
            findings.append({
                "severity": "medium",
                "issue": f"Domain '{name}' has an SPF record missing an active sending service.",
            })
    return findings
