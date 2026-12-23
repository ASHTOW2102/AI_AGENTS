# StaleBloatedIndexReindexGapAudit

Flags database indexes that have grown heavily bloated with no scheduled reindex, inflating storage and slowing every write that touches them.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
