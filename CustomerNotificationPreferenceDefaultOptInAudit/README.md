# CustomerNotificationPreferenceDefaultOptInAudit

Flags new notification channels shipped with a default opt-in for existing customers who never explicitly consented, risking a compliance complaint in regions requiring affirmative consent.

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
