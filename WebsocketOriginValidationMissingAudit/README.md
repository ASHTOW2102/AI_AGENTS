# WebsocketOriginValidationMissingAudit

Flags WebSocket endpoints that accept upgrade requests without validating the Origin header, exposing them to cross-site WebSocket hijacking.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
