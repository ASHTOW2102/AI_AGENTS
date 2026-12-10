# JWTAlgorithmConfusionAudit

Flags JWT verification code that accepts the 'none' algorithm or allows algorithm selection from the token header.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
