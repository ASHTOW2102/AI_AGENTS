"""Flags production-targeted load tests leaving synthetic test records uncleaned."""

from typing import Any


def audit(load_tests: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for test in load_tests:
        name = test.get("test_name", "unknown")
        ran_against_production = test.get("ran_against_production_database", False)
        cleanup_confirmed = test.get("post_test_cleanup_confirmed", False)
        synthetic_record_count = test.get("synthetic_record_count_remaining", 0)
        records_visible_to_customers = test.get("records_visible_to_customers", False)

        if not ran_against_production or cleanup_confirmed or synthetic_record_count == 0:
            continue

        if records_visible_to_customers:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} left {synthetic_record_count} synthetic records in production "
                    "that are visible to customers, with cleanup never confirmed."
                ),
            })
        elif synthetic_record_count > 10_000:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} left {synthetic_record_count} synthetic records in production "
                    "with cleanup never confirmed."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} left {synthetic_record_count} synthetic records in production "
                    "with cleanup never confirmed."
                ),
            })
    return findings
