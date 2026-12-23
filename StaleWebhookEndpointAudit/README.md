# StaleWebhookEndpointAudit

Flags webhook subscriber endpoints that keep failing delivery for a long stretch but are never auto-deactivated, so the publisher keeps paying retry cost for a dead consumer.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
