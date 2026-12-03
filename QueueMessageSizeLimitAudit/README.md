# QueueMessageSizeLimitAudit

Flags message queues with no enforced maximum message size, letting an oversized payload exhaust consumer memory or exceed broker limits unpredictably.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
