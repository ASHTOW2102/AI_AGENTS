# EdgeCacheHitRatioDropAudit

Flags edge cache deployments whose hit ratio has dropped more than the acceptable threshold.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
