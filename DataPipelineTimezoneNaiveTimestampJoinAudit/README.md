# DataPipelineTimezoneNaiveTimestampJoinAudit

Flags data pipeline joins between a timezone-naive timestamp source and a timezone-aware one on a time-inclusive key, which silently misaligns rows by the UTC offset.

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
