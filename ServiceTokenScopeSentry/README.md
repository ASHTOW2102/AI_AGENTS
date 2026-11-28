# ServiceTokenScopeSentry

Flags internal service-to-service tokens with no audience restriction, letting a token issued for one service be replayed against any other service that trusts the same issuer.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
