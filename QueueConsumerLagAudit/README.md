# QueueConsumerLagAudit

Flags queues whose current backlog exceeds the application's own configured maximum acceptable backlog size.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
