# ProtoFieldNumberReuseAudit

Flags Protocol Buffer schema changes that reuse a previously deleted field number, which silently corrupts data for clients on an older schema version.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
