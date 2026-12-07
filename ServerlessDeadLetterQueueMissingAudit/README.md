# ServerlessDeadLetterQueueMissingAudit

Flags serverless functions triggered asynchronously with no dead-letter queue configured, silently discarding events after exhausting retries.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
