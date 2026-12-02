# CloudLogRetentionGapAudit

Flags log groups retained for less time than the organization's own minimum required retention, leaving a gap during later incident investigation.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
