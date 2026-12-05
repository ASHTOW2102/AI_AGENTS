# DNSDNSSECValidationAudit

Flags DNS zones with DNSSEC signing enabled but validation not enforced by resolvers, leaving spoofed responses undetected despite the signatures existing.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
