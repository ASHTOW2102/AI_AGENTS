# CloudKeyPairReuseAudit

Flags SSH key pairs reused across multiple environments, so compromising one environment's key immediately grants access to every other environment sharing it.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
