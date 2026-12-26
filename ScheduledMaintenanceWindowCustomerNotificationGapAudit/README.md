# ScheduledMaintenanceWindowCustomerNotificationGapAudit

Flags maintenance windows that cause downtime but either send no customer notification at all, or send it with less lead time than the committed notice period.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
