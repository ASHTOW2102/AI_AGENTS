# UserSessionConcurrencyLimitMissingAudit

Flags accounts, especially privileged ones, that have no configured limit on concurrent active sessions, making stolen-credential abuse harder to detect and contain.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
