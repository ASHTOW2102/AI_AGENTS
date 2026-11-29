# RobotPowerBudgetAudit

Flags robots whose total peak power draw across all subsystems exceeds the power supply's rated output.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
