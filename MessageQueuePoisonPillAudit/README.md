# MessageQueuePoisonPillAudit

Flags queues with no maximum receive count / dead-letter redirect configured, letting a malformed poison-pill message loop forever and block the queue.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
