# ContainerLivenessProbeMissingAudit

Flags containers with no liveness probe configured, preventing the orchestrator from automatically restarting a hung or deadlocked process.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
