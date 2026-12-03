# MessageQueuePartitionSkewAudit

Flags topics whose busiest partition carries far more messages than its quietest, concentrating consumer load on a single partition instead of spreading it evenly.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
