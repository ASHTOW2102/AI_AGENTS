# MessageQueueEncryptionAtRestAudit

Flags message queues storing in-flight messages with encryption at rest disabled, leaving queued message bodies readable from the underlying storage.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
