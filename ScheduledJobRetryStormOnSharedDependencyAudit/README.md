# ScheduledJobRetryStormOnSharedDependencyAudit

Flags scheduled jobs that share a downstream dependency with many other jobs and retry on failure with too short a backoff, risking a synchronized retry storm that overwhelms the shared dependency.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
