# CloudCostReservedInstanceCoverageAudit

Flags accounts whose on-demand compute spend ratio has exceeded the configured threshold, indicating under-utilized reserved instance/savings plan coverage.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
