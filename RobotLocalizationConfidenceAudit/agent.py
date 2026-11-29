"""Flags robots operating with a localization confidence below the minimum required threshold while taking no corrective action for it."""
from typing import Any


def audit(localization: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    confidence = localization.get("confidence_score", 1.0)
    min_required = localization.get("min_required_confidence", 0)
    if confidence < min_required and not localization.get("acts_on_low_confidence"):
        findings.append({"severity": "high", "issue": f"Localization confidence ({confidence}) is below the minimum ({min_required}) with no corrective action taken."})
    return findings
