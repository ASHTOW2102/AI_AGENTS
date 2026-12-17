# EventSchemaBackwardCompatibilityAudit

Flags event/message schema changes that remove or retype a field still consumed by an active downstream subscriber.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
