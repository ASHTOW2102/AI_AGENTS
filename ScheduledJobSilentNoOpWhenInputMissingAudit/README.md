# ScheduledJobSilentNoOpWhenInputMissingAudit

Flags scheduled jobs that report success when their expected input file or upstream table is actually missing, letting a broken upstream dependency go unnoticed for cycles.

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
