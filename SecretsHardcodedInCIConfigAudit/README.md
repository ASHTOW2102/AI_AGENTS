# SecretsHardcodedInCIConfigAudit

Flags CI/CD pipeline configuration files that contain hardcoded credentials instead of referencing a secrets manager or encrypted variable store.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
