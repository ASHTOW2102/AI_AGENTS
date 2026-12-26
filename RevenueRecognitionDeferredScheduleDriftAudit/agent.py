"""Audit deferred revenue recognition schedules for entries that have drifted from the underlying subscription term."""
from typing import Any


def audit(schedules: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for sched in schedules:
        contract_id = sched.get("contract_id", "<unknown>")
        schedule_term_months = sched.get("schedule_term_months", 0)
        actual_contract_term_months = sched.get("actual_contract_term_months", 0)
        contract_was_amended = sched.get("contract_was_amended", False)

        if contract_was_amended and schedule_term_months != actual_contract_term_months:
            findings.append({
                "severity": "high",
                "issue": f"Contract '{contract_id}' was amended to {actual_contract_term_months} months but its revenue schedule still reflects {schedule_term_months} months.",
            })
        elif schedule_term_months != actual_contract_term_months:
            findings.append({
                "severity": "medium",
                "issue": f"Contract '{contract_id}' revenue schedule term ({schedule_term_months}mo) does not match the contract term ({actual_contract_term_months}mo).",
            })
    return findings
