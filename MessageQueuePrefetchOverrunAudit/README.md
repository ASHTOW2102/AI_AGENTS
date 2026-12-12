# MessageQueuePrefetchOverrunAudit

Flags message queue consumers configured with a prefetch count above the safe processing capacity.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
