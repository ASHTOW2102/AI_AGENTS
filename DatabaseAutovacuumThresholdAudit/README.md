# DatabaseAutovacuumThresholdAudit

Flags tables whose dead tuple percentage has already exceeded the configured autovacuum threshold, meaning vacuuming is not keeping pace with write/delete churn.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
