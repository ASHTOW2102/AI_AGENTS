# OnCallRotationTimezoneGapAudit

Flags on-call rotation handoffs that land outside any covering member's working hours, a common cause of missed pages right after handoff.

## Usage

```python
from agent import audit

findings = audit([...])
```

Each finding is a dict with `severity` (`"high"`, `"medium"`, or `"low"`) and `issue` keys.

## Tests

```bash
python -m unittest discover -s tests
```
