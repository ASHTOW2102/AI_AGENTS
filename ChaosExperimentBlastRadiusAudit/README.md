# ChaosExperimentBlastRadiusAudit

Flags chaos engineering experiments configured without a bounded blast radius or abort conditions.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
