# MobileAppInsecureRandomAudit

Flags mobile apps generating security tokens with a non-cryptographic random number generator, making the token predictable to an attacker who can model the PRNG state.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
