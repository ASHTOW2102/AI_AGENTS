# ServerSideRequestForgeryTargetAudit

Flags server-side fetch/webhook-delivery code that resolves a user-supplied URL without blocking internal/metadata-service address ranges, exposing an SSRF path.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
