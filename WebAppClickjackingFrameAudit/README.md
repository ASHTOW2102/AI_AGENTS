# WebAppClickjackingFrameAudit

Flags web responses missing both X-Frame-Options and a frame-ancestors CSP directive, leaving pages embeddable in a malicious iframe for clickjacking.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
