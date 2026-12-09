# KafkaConsumerLagThresholdAudit

Flags Kafka consumer groups whose lag exceeds safe thresholds relative to partition throughput.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
