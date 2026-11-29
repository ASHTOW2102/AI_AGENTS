# RobotFirmwareOTARollbackAudit

Flags robot firmware update mechanisms with no automatic rollback on a failed over-the-air update, risking a bricked or unsafe robot in the field.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
