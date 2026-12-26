# BatchJobConcurrencyLimitExceededAudit

Flags batch jobs whose maximum concurrency, multiplied by connections per instance, can exceed a downstream resource's connection limit, risking a self-inflicted outage during a backlog catch-up run.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
