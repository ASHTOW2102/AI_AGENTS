# DatabaseConnectionPoolSaturationAudit

Flags database connection pools where active connections have exceeded the configured saturation warning threshold, risking request queuing or timeouts.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
