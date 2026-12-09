# QueueMissingDeadLetterPathAudit

Flags message queues without a configured dead-letter queue, risking silent message loss on repeated failures.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
