# StaleFeatureFlagDefaultMismatchAudit

Flags feature flags whose hardcoded fallback default no longer matches the value the remote flag service has been serving for a long time, so an outage would silently flip behavior.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
