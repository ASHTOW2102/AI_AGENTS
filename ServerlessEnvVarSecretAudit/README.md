# ServerlessEnvVarSecretAudit

Flags serverless functions storing secrets directly as plaintext environment variables instead of referencing a secrets manager.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
