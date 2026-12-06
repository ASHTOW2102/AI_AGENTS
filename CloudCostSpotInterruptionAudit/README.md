# CloudCostSpotInterruptionAudit

Flags workloads running on spot/preemptible instances with no interruption handler registered, losing in-flight work when the instance is reclaimed.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
