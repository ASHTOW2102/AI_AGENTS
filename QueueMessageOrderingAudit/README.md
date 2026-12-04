# QueueMessageOrderingAudit

Flags queues requiring strict message ordering that are configured with standard (non-FIFO) delivery, risking out-of-order processing.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
