# DatabaseAutoincrementExhaustionAudit

Flags auto-increment primary key columns whose current value has crossed the configured warning ratio of the column type's maximum range, risking insert failures once exhausted.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
