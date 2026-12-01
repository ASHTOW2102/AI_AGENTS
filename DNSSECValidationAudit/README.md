# DNSSECValidationAudit

Flags DNS resolvers that do not validate DNSSEC signatures, leaving clients open to cache poisoning and spoofed responses.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
