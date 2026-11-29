# RobotBatteryThermalAudit

Flags robot battery packs running above their rated safe temperature, a precursor to thermal runaway.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
