"""Audit JWT verification for algorithm-confusion exposure."""
from typing import Any


def audit(verifiers: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for verifier in verifiers:
        name = verifier.get("name", "<unknown>")
        pins_expected_algorithm = verifier.get("pins_expected_algorithm", False)
        accepts_none_algorithm = verifier.get("accepts_none_algorithm", False)

        if accepts_none_algorithm:
            findings.append({
                "severity": "high",
                "issue": f"Verifier '{name}' accepts the 'none' JWT algorithm.",
            })
        elif not pins_expected_algorithm:
            findings.append({
                "severity": "high",
                "issue": f"Verifier '{name}' trusts the algorithm from the token header instead of pinning one.",
            })
    return findings
