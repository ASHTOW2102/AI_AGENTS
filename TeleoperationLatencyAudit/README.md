# TeleoperationLatencyAudit

Flags teleoperated robots whose round-trip control latency exceeds the safe bound with no predictive display to compensate the operator's perception of delay.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
