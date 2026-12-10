# AutoscalerCooldownThrashAudit

Flags autoscaler configurations with scale-in/scale-out cooldowns too short, causing thrashing under fluctuating load.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
