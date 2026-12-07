"""Flags mobile WebViews that expose a native JavaScript bridge interface while also loading untrusted or remote web content, allowing malicious pages to invoke native code."""
from typing import Any


def audit(webview: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if webview.get("exposes_js_interface") and webview.get("loads_untrusted_content"):
        findings.append({"severity": "high", "issue": "WebView exposes a native JS interface while loading untrusted content, risking native code invocation."})
    return findings
