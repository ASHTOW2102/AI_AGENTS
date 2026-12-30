# DataLakeFileFormatSchemaInferenceDriftAudit

Flags data lake tables relying on schema inference where a producer's recent file structure change silently shifted the inferred schema, breaking downstream column assumptions.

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
