# MessageQueueRedriveLoopAudit

Flags dead-letter queue redrive configurations where the DLQ's redrive policy points back at the original source queue, creating an infinite redrive loop.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
