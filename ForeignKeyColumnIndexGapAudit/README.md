# ForeignKeyColumnIndexGapAudit

Flags foreign-key columns that have no supporting index, making every join or cascade-delete on them a full table scan.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
