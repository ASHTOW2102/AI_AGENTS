"""Audit third-party script tags for missing subresource integrity."""
from typing import Any


def audit(scripts: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for script in scripts:
        src = script.get("src", "<unknown>")
        has_integrity_hash = script.get("has_integrity_hash", False)
        is_third_party = script.get("is_third_party", False)
        loads_on_checkout_page = script.get("loads_on_checkout_page", False)

        if is_third_party and not has_integrity_hash and loads_on_checkout_page:
            findings.append({
                "severity": "high",
                "issue": f"Third-party script '{src}' loads on the checkout page with no integrity hash.",
            })
        elif is_third_party and not has_integrity_hash:
            findings.append({
                "severity": "medium",
                "issue": f"Third-party script '{src}' has no subresource integrity hash.",
            })
    return findings
