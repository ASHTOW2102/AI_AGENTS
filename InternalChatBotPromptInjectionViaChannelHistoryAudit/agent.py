"""Flags chatbot integrations feeding unsanitized channel history into an LLM prompt."""

from typing import Any


def audit(bots: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for bot in bots:
        name = bot.get("bot_name", "unknown")
        includes_raw_channel_history = bot.get("includes_raw_channel_history_in_prompt", False)
        sanitizes_instructions = bot.get("sanitizes_embedded_instructions", False)
        has_tool_access = bot.get("has_tool_execution_access", False)
        channel_membership_open = bot.get("channel_membership_is_open", False)

        if not includes_raw_channel_history or sanitizes_instructions:
            continue

        if has_tool_access and channel_membership_open:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} feeds raw channel history into its prompt with no sanitization, "
                    "has tool execution access, and sits in an openly-joinable channel, letting "
                    "any member plant an instruction the bot will later execute for someone else."
                ),
            })
        elif has_tool_access:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} feeds raw channel history into its prompt with no sanitization "
                    "and has tool execution access."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} feeds raw channel history into its prompt with no sanitization."
                ),
            })
    return findings
