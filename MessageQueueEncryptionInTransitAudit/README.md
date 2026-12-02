# MessageQueueEncryptionInTransitAudit

Flags message queues with no encryption in transit, exposing message contents to anyone able to observe the network path.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
