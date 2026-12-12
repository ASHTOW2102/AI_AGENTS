# KafkaTopicRetentionMismatchAudit

Flags Kafka topics configured with retention shorter than downstream consumers require.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
