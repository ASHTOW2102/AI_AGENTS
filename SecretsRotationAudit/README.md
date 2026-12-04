# SecretsRotationAudit

Flags secrets (API keys, passwords, tokens) that have exceeded their configured maximum rotation age without being rotated.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
