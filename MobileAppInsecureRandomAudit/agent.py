"""Flags mobile apps generating security tokens with a non-cryptographic random number generator, making the token predictable to an attacker who can model the PRNG state."""
from typing import Any


def audit(app: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not app.get("uses_crypto_secure_random_for_tokens"):
        findings.append({"severity": "high", "issue": "Security tokens are generated with a non-cryptographic random number generator."})
    return findings
