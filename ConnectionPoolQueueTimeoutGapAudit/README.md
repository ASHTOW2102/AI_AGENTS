# ConnectionPoolQueueTimeoutGapAudit

Flags database connection pools that peaked near their configured max with no queue timeout set, risking total request stall instead of graceful backpressure.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
