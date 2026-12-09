# DNSZoneWildcardRecordAudit

Flags DNS zones with wildcard records that could unintentionally resolve unexpected subdomains.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
