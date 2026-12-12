# LoadShedderThresholdBreachAudit

Flags load shedding systems dropping a higher percentage of requests than the acceptable threshold.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
