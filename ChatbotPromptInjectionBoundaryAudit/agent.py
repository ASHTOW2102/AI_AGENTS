"""Audit chatbot prompt assembly for missing untrusted-content delimiters."""
from typing import Any


def audit(prompt_templates: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for template in prompt_templates:
        name = template.get("name", "<unknown>")
        delimits_untrusted_content = template.get("delimits_untrusted_content", False)
        includes_untrusted_content = template.get("includes_untrusted_content", False)
        has_elevated_tool_access = template.get("has_elevated_tool_access", False)

        if includes_untrusted_content and not delimits_untrusted_content and has_elevated_tool_access:
            findings.append({
                "severity": "high",
                "issue": f"Template '{name}' mixes untrusted content with instructions and grants elevated tool access.",
            })
        elif includes_untrusted_content and not delimits_untrusted_content:
            findings.append({
                "severity": "medium",
                "issue": f"Template '{name}' mixes untrusted content with instructions without a delimiter.",
            })
    return findings
