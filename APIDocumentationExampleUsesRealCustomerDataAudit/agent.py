"""Flags API docs whose examples appear to contain real customer data instead of placeholders."""

from typing import Any


def audit(docs: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for doc in docs:
        name = doc.get("doc_page_name", "unknown")
        example_contains_suspected_real_data = doc.get("example_contains_suspected_real_data", False)
        data_type_suspected = doc.get("suspected_real_data_type", "")
        doc_is_publicly_published = doc.get("doc_is_publicly_published", False)

        if not example_contains_suspected_real_data:
            continue

        if doc_is_publicly_published and data_type_suspected in ("email", "card_last4", "full_name"):
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} is publicly published and its example appears to contain a real "
                    f"customer {data_type_suspected}, left over from a copy-pasted session."
                ),
            })
        elif doc_is_publicly_published:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} is publicly published and its example appears to contain "
                    f"suspected real data ({data_type_suspected})."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name}'s example appears to contain suspected real data "
                    f"({data_type_suspected}), though the doc isn't public."
                ),
            })
    return findings
