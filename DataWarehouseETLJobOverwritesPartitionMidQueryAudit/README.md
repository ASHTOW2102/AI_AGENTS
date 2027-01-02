# DataWarehouseETLJobOverwritesPartitionMidQueryAudit

Flags ETL load jobs that overwrite a table partition in place rather than swapping in a new one atomically, especially when there's no query isolation guaranteeing in-flight analytical queries aren't reading a half-overwritten partition.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
