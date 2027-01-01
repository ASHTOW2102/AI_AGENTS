"""Audit third-party embedded widget scripts for missing subresource integrity hashes."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("no_subresource_integrity_hash", False)
        flag_b = item.get("loaded_on_checkout_page", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Widget '{name}' has no integrity hash and loads on the checkout page.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Widget '{name}' has no integrity hash.",
            })
    return findings
