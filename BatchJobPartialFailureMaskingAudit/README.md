# BatchJobPartialFailureMaskingAudit

Flags batch jobs that report overall success even when a subset of individual items failed, masking partial failures from monitoring.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
