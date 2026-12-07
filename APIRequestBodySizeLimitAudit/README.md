# APIRequestBodySizeLimitAudit

Flags API endpoints accepting request bodies with no maximum size limit enforced, allowing a single oversized payload to exhaust memory or disk buffering.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
