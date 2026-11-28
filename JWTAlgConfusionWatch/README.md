# JWTAlgConfusionWatch

Flags JWT verifiers that accept the 'none' algorithm or trust the algorithm named in the token header instead of a server-side allowlist, both classic signature-bypass bugs.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
