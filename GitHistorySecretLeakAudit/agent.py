"""Audit git history for secrets removed from HEAD but still in history."""
from typing import Any


def audit(repos: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for repo in repos:
        name = repo.get("name", "<unknown>")
        secret_in_head = repo.get("secret_in_head", False)
        secret_in_history = repo.get("secret_in_history", False)
        secret_was_rotated = repo.get("secret_was_rotated", False)

        if secret_in_history and not secret_in_head and not secret_was_rotated:
            findings.append({
                "severity": "high",
                "issue": f"Repo '{name}' removed a secret from HEAD but it remains in git history and was never rotated.",
            })
        elif secret_in_history and not secret_was_rotated:
            findings.append({
                "severity": "medium",
                "issue": f"Repo '{name}' has a secret in git history that was never rotated.",
            })
    return findings
