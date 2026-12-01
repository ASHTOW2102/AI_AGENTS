# SecretsScanningPreCommitAudit

Flags repositories with no pre-commit secret scanning, relying entirely on after-the-fact server-side scanning to catch a credential before it's ever pushed.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
