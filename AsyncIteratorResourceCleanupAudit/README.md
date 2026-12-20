# AsyncIteratorResourceCleanupAudit

Flags async generators/iterators that hold an open resource (file, connection) but never close it if the consumer breaks out early.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
