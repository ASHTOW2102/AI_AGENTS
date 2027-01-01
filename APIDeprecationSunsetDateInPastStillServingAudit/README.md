# APIDeprecationSunsetDateInPastStillServingAudit

Flags API endpoints whose published deprecation sunset date has already passed but which are still live and serving traffic, meaning the documented removal timeline no longer matches reality for any caller relying on it.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
