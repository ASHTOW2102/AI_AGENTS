# WebAppFaviconHijackAudit

Flags web apps serving favicon.ico or other static assets from a third-party or user-writable origin, allowing the icon to be swapped for a phishing lure.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
