"""Flags repos with a database credential present in git history even after later removal."""

from typing import Any


def audit(repos: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for repo in repos:
        name = repo.get("repo_name", "unknown")
        credential_found_in_history = repo.get("credential_found_in_git_history", False)
        credential_was_rotated_after_removal = repo.get("credential_was_rotated_after_removal", False)
        repo_is_public = repo.get("repo_is_public", False)
        history_was_rewritten = repo.get("history_was_rewritten_to_purge", False)

        if not credential_found_in_history or credential_was_rotated_after_removal:
            continue

        if repo_is_public and not history_was_rewritten:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} is public and still has an unrotated credential retrievable "
                    "from git history even though it was removed from the current tree."
                ),
            })
        elif not history_was_rewritten:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} still has an unrotated credential retrievable from git history."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} had a credential in git history; history was rewritten but the "
                    "credential was never confirmed rotated."
                ),
            })
    return findings
