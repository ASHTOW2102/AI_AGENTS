"""Audit feature gates for client-only enforcement of sensitive checks."""
from typing import Any


def audit(gates: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for gate in gates:
        name = gate.get("name", "<unknown>")
        enforced_server_side = gate.get("enforced_server_side", True)
        is_billing_sensitive = gate.get("is_billing_sensitive", False)
        is_security_sensitive = gate.get("is_security_sensitive", False)

        if not enforced_server_side and (is_billing_sensitive or is_security_sensitive):
            findings.append({
                "severity": "high",
                "issue": f"Gate '{name}' is only enforced client-side despite being sensitive.",
            })
        elif not enforced_server_side:
            findings.append({
                "severity": "low",
                "issue": f"Gate '{name}' is only enforced client-side.",
            })
    return findings
