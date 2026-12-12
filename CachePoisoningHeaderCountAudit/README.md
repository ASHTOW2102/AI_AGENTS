# CachePoisoningHeaderCountAudit

Flags HTTP caches configured to vary on more unkeyed headers than is safe against cache poisoning.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
