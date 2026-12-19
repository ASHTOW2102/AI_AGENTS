# ConcurrentFileWriteCorruptionAudit

Flags file-write code paths lacking atomic write-and-rename semantics, risking a torn/corrupted file if two writers race.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
