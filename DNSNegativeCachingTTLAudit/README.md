# DNSNegativeCachingTTLAudit

Flags DNS zones with a SOA negative caching TTL (minimum field) set too high, causing resolvers to cache NXDOMAIN responses long after a record has been correctly added.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
