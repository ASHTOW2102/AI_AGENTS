# QueueConsumerIdempotencyAudit

Flags queue consumers with no idempotency key check, causing duplicate message redelivery to be processed more than once.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
