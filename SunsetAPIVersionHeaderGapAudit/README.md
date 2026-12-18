# SunsetAPIVersionHeaderGapAudit

Flags API versions marked internally as deprecated that do not send a Deprecation/Sunset header, leaving clients unaware.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
