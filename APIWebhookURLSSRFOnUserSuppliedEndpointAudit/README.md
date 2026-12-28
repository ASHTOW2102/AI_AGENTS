# APIWebhookURLSSRFOnUserSuppliedEndpointAudit

Flags webhook configuration endpoints that accept a user-supplied callback URL with no validation against internal IP ranges, enabling SSRF against internal services.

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
