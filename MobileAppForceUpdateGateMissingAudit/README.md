# MobileAppForceUpdateGateMissingAudit

Flags mobile apps with no enforced minimum version, letting a growing share of users sit on a deprecated backend API that the server team can no longer safely remove.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
