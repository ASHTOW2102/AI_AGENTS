# DataPipelinePartialWriteOnCrashNoCleanupAudit

Flags data pipeline stages that can crash mid-write with no cleanup step to remove partially written rows, especially when the stage writes directly into a shared table read by other consumers.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
