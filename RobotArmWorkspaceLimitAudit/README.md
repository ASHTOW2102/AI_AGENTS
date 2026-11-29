# RobotArmWorkspaceLimitAudit

Flags robot arms with no software-enforced joint limit stop, relying on hardware hard stops alone to prevent self-collision or workspace violations.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
