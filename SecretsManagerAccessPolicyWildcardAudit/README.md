# SecretsManagerAccessPolicyWildcardAudit

Flags secrets-manager access policies scoped with a bare wildcard resource pattern, granting access to every secret in the account instead of just the ones a service actually needs.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
