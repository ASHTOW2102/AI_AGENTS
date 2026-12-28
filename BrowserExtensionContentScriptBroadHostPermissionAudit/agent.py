"""Flags browser extensions requesting broad host permissions beyond their stated functionality's needs."""

from typing import Any


def audit(extensions: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for ext in extensions:
        name = ext.get("extension_name", "unknown")
        requests_all_urls = ext.get("requests_all_urls_permission", False)
        required_domain_count = ext.get("functionally_required_domain_count", 0)
        reads_page_content = ext.get("reads_page_content", False)
        install_count = ext.get("active_install_count", 0)

        if not requests_all_urls or required_domain_count == 0:
            continue

        if reads_page_content and install_count > 10_000:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} requests all-URLs host permission and reads page content, "
                    f"despite only needing {required_domain_count} specific domains, across "
                    f"{install_count} active installs."
                ),
            })
        elif reads_page_content:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} requests all-URLs host permission and reads page content, "
                    f"despite only needing {required_domain_count} specific domains."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} requests all-URLs host permission despite only needing "
                    f"{required_domain_count} specific domains."
                ),
            })
    return findings
