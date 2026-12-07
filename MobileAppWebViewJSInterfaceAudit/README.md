# MobileAppWebViewJSInterfaceAudit

Flags mobile WebViews that expose a native JavaScript bridge interface while also loading untrusted or remote web content, allowing malicious pages to invoke native code.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
