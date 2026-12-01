# ServerlessDeadCodeAudit

Flags serverless functions with zero invocations over the last 90 days, dead deployments that still carry cost, permissions, and attack surface.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
