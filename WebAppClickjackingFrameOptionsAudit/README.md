# WebAppClickjackingFrameOptionsAudit

Flags pages with neither an X-Frame-Options header nor a CSP frame-ancestors directive, leaving them embeddable in a malicious clickjacking iframe.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
