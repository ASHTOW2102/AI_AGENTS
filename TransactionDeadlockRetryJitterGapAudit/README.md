# TransactionDeadlockRetryJitterGapAudit

Flags jobs that retry deadlocked database transactions immediately with no backoff jitter, which under load turns a handful of deadlocks into a self-sustaining retry storm.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
