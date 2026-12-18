# DatabaseConnectionStringLoggedAudit

Flags application logs that print a full database connection string, including embedded credentials, during startup or error handling.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
