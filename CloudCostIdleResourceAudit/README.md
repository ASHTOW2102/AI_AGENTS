# CloudCostIdleResourceAudit

Flags provisioned compute resources whose utilization has stayed below the configured idle threshold for longer than the grace period, indicating wasted spend.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
