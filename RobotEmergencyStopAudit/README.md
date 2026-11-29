# RobotEmergencyStopAudit

Flags robots with no hardware emergency stop, or whose e-stop response time exceeds the safety-rated maximum.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
