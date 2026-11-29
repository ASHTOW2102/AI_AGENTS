# RobotSoftwareWatchdogAudit

Flags robot control software with no watchdog timer, so a hung process leaves actuators holding their last command instead of entering a safe state.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
