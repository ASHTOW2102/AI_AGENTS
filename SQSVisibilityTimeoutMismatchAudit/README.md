# SQSVisibilityTimeoutMismatchAudit

Flags SQS queues whose visibility timeout is shorter than the consumer's expected processing time, causing duplicate delivery.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
