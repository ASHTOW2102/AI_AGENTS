"""Flags WAF rules that pattern-match without normalizing common request encodings first."""

from typing import Any


def audit(waf_rules: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for rule in waf_rules:
        name = rule.get("rule_set_name", "unknown")
        normalizes_encoding_before_matching = rule.get("normalizes_encoding_before_matching", False)
        recent_bypass_detected = rule.get("recent_encoded_bypass_detected", False)
        protects_critical_endpoint = rule.get("protects_critical_endpoint", False)

        if normalizes_encoding_before_matching:
            continue

        if recent_bypass_detected and protects_critical_endpoint:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} matches on raw, unnormalized request bodies protecting a "
                    "critical endpoint, and a recent encoded bypass was already detected."
                ),
            })
        elif recent_bypass_detected:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} matches on raw, unnormalized request bodies, and a recent "
                    "encoded bypass was already detected."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} matches on raw, unnormalized request bodies, which a trivially "
                    "re-encoded payload could slip past."
                ),
            })
    return findings
