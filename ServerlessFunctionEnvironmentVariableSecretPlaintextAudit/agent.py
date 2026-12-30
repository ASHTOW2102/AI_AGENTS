"""Flags serverless functions storing secrets as plaintext environment variables."""

from typing import Any


def audit(functions: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for fn in functions:
        name = fn.get("function_name", "unknown")
        has_plaintext_secret_env_var = fn.get("has_plaintext_secret_env_var", False)
        secret_appears_in_deploy_logs = fn.get("secret_appears_in_deploy_logs", False)
        console_access_user_count = fn.get("console_access_user_count", 0)

        if not has_plaintext_secret_env_var:
            continue

        if secret_appears_in_deploy_logs and console_access_user_count > 10:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} stores a secret as a plaintext environment variable that also "
                    f"appears in deploy logs, readable by {console_access_user_count} people "
                    "with console access."
                ),
            })
        elif secret_appears_in_deploy_logs:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} stores a secret as a plaintext environment variable that appears "
                    "in deploy logs."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} stores a secret as a plaintext environment variable instead of a "
                    "secrets manager reference."
                ),
            })
    return findings
