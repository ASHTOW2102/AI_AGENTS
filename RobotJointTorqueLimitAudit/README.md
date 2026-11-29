# RobotJointTorqueLimitAudit

Flags robot joints commanded to exceed their own rated maximum torque, risking gearbox damage or a runaway motion.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
