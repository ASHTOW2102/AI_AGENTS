"""Audit data anonymization pipelines for using a reversible hash (e.g. unsalted) in place of true anonymization."""
from typing import Any


def audit(fields: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for field in fields:
        name = field.get("name", "<unknown>")
        method = field.get("method", "<unknown>")
        is_salted = field.get("is_salted", False)
        source_value_space_is_small = field.get("source_value_space_is_small", False)

        if method == "hash" and not is_salted and source_value_space_is_small:
            findings.append({
                "severity": "high",
                "issue": f"Field '{name}' is anonymized with an unsalted hash over a small value space, making it reversible by brute-forcing the input.",
            })
        elif method == "hash" and not is_salted:
            findings.append({
                "severity": "medium",
                "issue": f"Field '{name}' is anonymized with an unsalted hash, weaker than salted hashing.",
            })
    return findings
