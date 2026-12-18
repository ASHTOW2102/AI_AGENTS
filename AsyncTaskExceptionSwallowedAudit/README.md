# AsyncTaskExceptionSwallowedAudit

Flags background async tasks whose exceptions are never observed or logged, so failures disappear silently.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
