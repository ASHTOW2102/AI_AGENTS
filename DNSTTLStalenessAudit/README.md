# DNSTTLStalenessAudit

Flags DNS records configured with a TTL longer than recommended for records expected to change.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
