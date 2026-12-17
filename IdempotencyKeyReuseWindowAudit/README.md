# IdempotencyKeyReuseWindowAudit

Flags write APIs whose idempotency-key retention window is shorter than typical client retry windows, allowing accidental duplicate writes.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
