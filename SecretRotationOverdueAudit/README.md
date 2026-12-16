# SecretRotationOverdueAudit

Flags stored secrets (API keys, tokens, credentials) that have gone unrotated well past their configured rotation policy.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
