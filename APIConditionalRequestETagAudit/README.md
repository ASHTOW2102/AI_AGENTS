# APIConditionalRequestETagAudit

Flags API endpoints supporting conditional updates that fail to validate the If-Match ETag header, allowing lost-update race conditions.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
