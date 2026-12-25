# DatabaseQueryNPlusOneAudit

Flags endpoints whose query count scales with the number of rows returned, the signature of an N+1 query pattern from missing eager loading.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
