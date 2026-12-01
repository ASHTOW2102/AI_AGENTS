# MessageQueueBackpressureAudit

Flags queues where producer throughput exceeds consumer throughput with no backpressure mechanism, guaranteeing an ever-growing backlog.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
