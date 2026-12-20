"""Audit process-spawning code for unsanitized environment variable injection."""
from typing import Any


def audit(spawn_calls: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for call in spawn_calls:
        name = call.get("name", "<unknown>")
        env_from_user_input = call.get("env_from_user_input", False)
        sanitizes_env_values = call.get("sanitizes_env_values", False)
        spawns_shell = call.get("spawns_shell", False)

        if env_from_user_input and not sanitizes_env_values and spawns_shell:
            findings.append({
                "severity": "high",
                "issue": f"'{name}' spawns a shell with unsanitized user-controlled environment variables.",
            })
        elif env_from_user_input and not sanitizes_env_values:
            findings.append({
                "severity": "medium",
                "issue": f"'{name}' passes unsanitized user-controlled values into a child process environment.",
            })
    return findings
