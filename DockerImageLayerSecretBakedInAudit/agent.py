"""Audit container image build history for secrets baked into an intermediate layer even if removed in a later layer."""
from typing import Any


def audit(images: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for image in images:
        name = image.get("name", "<unknown>")
        secret_in_intermediate_layer = image.get("secret_in_intermediate_layer", False)
        removed_in_later_layer = image.get("removed_in_later_layer", False)
        is_publicly_pushed = image.get("is_publicly_pushed", False)

        if secret_in_intermediate_layer and is_publicly_pushed:
            findings.append({
                "severity": "high",
                "issue": f"Image '{name}' has a secret baked into an intermediate layer and is pushed to a public registry; removing it later does not remove it from history.",
            })
        elif secret_in_intermediate_layer:
            findings.append({
                "severity": "medium",
                "issue": f"Image '{name}' has a secret baked into an intermediate layer, recoverable from layer history even if removed later.",
            })
    return findings
