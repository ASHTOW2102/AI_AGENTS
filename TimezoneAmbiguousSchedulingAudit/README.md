# TimezoneAmbiguousSchedulingAudit

Flags scheduled tasks or reminders stored as naive local times without a timezone, which silently shift during daylight-saving transitions.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
