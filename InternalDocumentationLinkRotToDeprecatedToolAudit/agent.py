"""Flags internal docs linking to a tool or dashboard that has since been deprecated."""

from typing import Any


def audit(doc_pages: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for page in doc_pages:
        name = page.get("page_name", "unknown")
        links_to_deprecated_tool = page.get("links_to_deprecated_tool", False)
        tool_name = page.get("deprecated_tool_name", "a retired tool")
        page_used_during_onboarding = page.get("page_used_during_onboarding", False)
        page_used_during_incidents = page.get("page_used_during_incidents", False)

        if not links_to_deprecated_tool:
            continue

        if page_used_during_incidents:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} links to {tool_name}, which has been deprecated, and this page "
                    "is referenced during incidents, sending responders to a dead end."
                ),
            })
        elif page_used_during_onboarding:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} links to {tool_name}, which has been deprecated, and this page "
                    "is used during onboarding."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} links to {tool_name}, which has been deprecated."
                ),
            })
    return findings
