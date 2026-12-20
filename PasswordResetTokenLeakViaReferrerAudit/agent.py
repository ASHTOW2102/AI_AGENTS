"""Audit password-reset pages for token leakage via Referer header."""
from typing import Any


def audit(pages: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for page in pages:
        name = page.get("name", "<unknown>")
        token_in_query_string = page.get("token_in_query_string", False)
        loads_third_party_resources = page.get("loads_third_party_resources", False)
        sets_referrer_policy = page.get("sets_referrer_policy", False)

        if token_in_query_string and loads_third_party_resources and not sets_referrer_policy:
            findings.append({
                "severity": "high",
                "issue": f"Page '{name}' can leak its reset token to third parties via the Referer header.",
            })
        elif token_in_query_string and not sets_referrer_policy:
            findings.append({
                "severity": "medium",
                "issue": f"Page '{name}' puts its reset token in the URL without a referrer policy.",
            })
    return findings
