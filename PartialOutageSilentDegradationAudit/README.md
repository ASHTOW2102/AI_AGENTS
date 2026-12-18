# PartialOutageSilentDegradationAudit

Flags services that fall back to cached or default data during a dependency outage without raising any alert, masking real degradation.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
