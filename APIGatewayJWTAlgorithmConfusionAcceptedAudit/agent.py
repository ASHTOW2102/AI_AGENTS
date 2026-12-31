"""Flags JWT verifiers accepting multiple algorithm families, enabling algorithm confusion."""

from typing import Any


def audit(verifiers: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for verifier in verifiers:
        name = verifier.get("service_name", "unknown")
        accepted_algorithms = set(verifier.get("accepted_jwt_algorithms", []))
        asymmetric = {"RS256", "RS384", "RS512", "ES256", "ES384", "ES512", "PS256"}
        symmetric = {"HS256", "HS384", "HS512"}
        accepts_both_families = bool(accepted_algorithms & asymmetric) and bool(accepted_algorithms & symmetric)
        public_key_is_published = verifier.get("public_key_is_published", False)
        protects_authentication = verifier.get("protects_authentication", False)

        if not accepts_both_families:
            continue

        if public_key_is_published and protects_authentication:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} accepts both asymmetric and symmetric JWT algorithms "
                    f"({', '.join(sorted(accepted_algorithms))}) on an authentication path "
                    "with a published public key, enabling an algorithm-confusion forgery."
                ),
            })
        elif protects_authentication:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} accepts both asymmetric and symmetric JWT algorithms on an "
                    "authentication path."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} accepts both asymmetric and symmetric JWT algorithms "
                    f"({', '.join(sorted(accepted_algorithms))})."
                ),
            })
    return findings
