# ServerlessAliasTrafficShiftingAudit

Flags serverless function alias deployments that shift 100% of traffic to a new version immediately, skipping a gradual canary rollout that would catch regressions early.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
