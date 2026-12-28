# ScheduledReportRecipientListStaleAfterReorgAudit

Flags scheduled report distribution lists that still include recipients who left the relevant team after a reorg, leaking internal reports to people who no longer need them.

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
