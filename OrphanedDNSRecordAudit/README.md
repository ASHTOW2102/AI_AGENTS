# OrphanedDNSRecordAudit

Flags DNS records still pointing at an endpoint or service that has since been decommissioned, a common setup for subdomain takeover.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
