# SwarmRobotCollisionAvoidanceAudit

Flags robot swarms with no inter-robot collision avoidance enabled, risking agents colliding with each other rather than just with the environment.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
