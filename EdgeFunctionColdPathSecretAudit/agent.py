"""Flags edge functions that fetch secrets from a slow cold-path on every invocation instead of caching within the runtime lifetime."""
from typing import Any


def audit(edge_function: dict) -> list[dict[str, str]]:
    findings = []
    if edge_function.get("fetches_secret_per_invocation") and not edge_function.get("secret_caching_enabled"):
        findings.append({"severity": "medium", "issue": "Secret is fetched on every invocation without caching, adding latency and secret-store load."})
    if edge_function.get("logs_secret_fetch_errors_verbosely"):
        findings.append({"severity": "high", "issue": "Secret fetch errors are logged verbosely, risking partial secret leakage into logs."})
    return findings
