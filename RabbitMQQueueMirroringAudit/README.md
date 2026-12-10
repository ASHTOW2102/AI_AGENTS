# RabbitMQQueueMirroringAudit

Flags RabbitMQ queues without mirroring/quorum replication in a clustered deployment, risking message loss on node failure.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
