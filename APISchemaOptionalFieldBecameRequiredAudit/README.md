# APISchemaOptionalFieldBecameRequiredAudit

Flags API schema changes that tighten an optional field to required while a measurable share of real clients are still omitting that field, which breaks them on the next request.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
