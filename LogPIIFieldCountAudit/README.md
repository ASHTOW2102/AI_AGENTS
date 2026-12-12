# LogPIIFieldCountAudit

Flags log entries containing more unredacted PII fields than policy allows.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
