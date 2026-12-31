# DatabaseConnectionPoolLeakOnExceptionPathAudit

Flags database access code paths that acquire a pooled connection but fail to release it on an exception path, slowly leaking the pool dry under sustained errors.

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
