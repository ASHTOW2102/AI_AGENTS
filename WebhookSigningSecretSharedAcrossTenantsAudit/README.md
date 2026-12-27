# WebhookSigningSecretSharedAcrossTenantsAudit

Flags multi-tenant webhook systems that sign every tenant's webhooks with one shared secret, letting one tenant forge payloads for another.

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
