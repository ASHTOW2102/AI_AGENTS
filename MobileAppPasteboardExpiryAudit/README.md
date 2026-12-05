# MobileAppPasteboardExpiryAudit

Flags mobile apps that copy sensitive data to the system clipboard with no expiry, leaving it readable by other apps indefinitely.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
