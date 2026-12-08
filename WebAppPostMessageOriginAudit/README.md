# WebAppPostMessageOriginAudit

Flags window.postMessage listeners that process incoming messages without validating event.origin, allowing any embedded or opened page to inject messages.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
