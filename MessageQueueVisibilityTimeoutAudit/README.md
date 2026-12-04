# MessageQueueVisibilityTimeoutAudit

Flags queues whose visibility timeout is shorter than the worker's typical processing time, causing duplicate delivery of in-flight messages.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
