# APIGatewayCachePoisoningAudit

Flags API gateways that key their response cache on the Host header without validating it, letting an attacker poison the shared cache with a forged host.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
