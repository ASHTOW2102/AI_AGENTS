# ServiceAccountTokenExpiryAudit

Flags service account tokens nearing expiry without a confirmed renewal process.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
