# SecretRotationLagAudit

Flags secrets that have gone unrotated longer than the configured maximum interval.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
