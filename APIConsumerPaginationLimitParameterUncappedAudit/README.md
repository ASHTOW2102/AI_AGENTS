# APIConsumerPaginationLimitParameterUncappedAudit

Flags paginated API endpoints that let the caller set an arbitrarily large page size with no server-enforced maximum, letting one request exhaust server memory.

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
