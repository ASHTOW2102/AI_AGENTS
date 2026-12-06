# MessageQueueBatchAckAudit

Flags queue consumers that acknowledge an entire batch as one unit, losing individually failed messages in the batch to silent drop instead of redelivery.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
