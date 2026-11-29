# ActuatorDutyCycleAudit

Flags actuators run at a duty cycle above their rated maximum, risking winding overheating and premature failure.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
