"""Audit load-test environment specs against production for sizing mismatches that invalidate the results."""
from typing import Any


def audit(tests: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for t in tests:
        name = t.get("name", "<unknown>")
        env_instance_count = t.get("env_instance_count", 0)
        prod_instance_count = t.get("prod_instance_count", 1)
        env_matches_prod_data_volume = t.get("env_matches_prod_data_volume", False)

        ratio = env_instance_count / prod_instance_count if prod_instance_count else 0
        if ratio < 0.5 and not env_matches_prod_data_volume:
            findings.append({
                "severity": "high",
                "issue": f"Load test '{name}' ran on {env_instance_count} instances (prod: {prod_instance_count}) with mismatched data volume, invalidating results.",
            })
        elif ratio < 0.5:
            findings.append({
                "severity": "medium",
                "issue": f"Load test '{name}' ran on {env_instance_count} instances versus {prod_instance_count} in production.",
            })
    return findings
