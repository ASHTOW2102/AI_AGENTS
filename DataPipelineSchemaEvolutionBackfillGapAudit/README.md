# DataPipelineSchemaEvolutionBackfillGapAudit

Flags new derived pipeline columns added without backfilling historical rows, which silently skews aggregate queries that span old and new data.

## Usage

```python
from agent import audit

findings = audit([...])
```

Each finding is a dict with `severity` (`"high"`, `"medium"`, or `"low"`) and `issue` keys.

## Tests

```bash
python -m unittest discover -s tests
```
