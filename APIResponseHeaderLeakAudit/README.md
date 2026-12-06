# APIResponseHeaderLeakAudit

Flags API responses that leak internal implementation details (server version, stack traces, internal hostnames) via response headers.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
