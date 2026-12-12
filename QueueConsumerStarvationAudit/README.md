# QueueConsumerStarvationAudit

Flags message queue consumer groups with more starved (idle while backlog exists) consumers than acceptable.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
