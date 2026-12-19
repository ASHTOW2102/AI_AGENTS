"""Audit balance-deduction code for double-spend race exposure."""
from typing import Any


def audit(operations: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for operation in operations:
        name = operation.get("name", "<unknown>")
        uses_atomic_decrement = operation.get("uses_atomic_decrement", False)
        uses_row_lock = operation.get("uses_row_lock", False)
        affects_monetary_balance = operation.get("affects_monetary_balance", False)

        if not uses_atomic_decrement and not uses_row_lock and affects_monetary_balance:
            findings.append({
                "severity": "high",
                "issue": f"Operation '{name}' deducts a monetary balance without an atomic decrement or row lock.",
            })
        elif not uses_atomic_decrement and not uses_row_lock:
            findings.append({
                "severity": "medium",
                "issue": f"Operation '{name}' deducts a value without an atomic decrement or row lock.",
            })
    return findings
