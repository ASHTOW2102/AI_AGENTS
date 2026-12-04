# APIBatchEndpointAuthAudit

Flags batch/bulk API endpoints that skip per-item authorization checks, allowing a caller to access or modify records they don't own via the batch path.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
