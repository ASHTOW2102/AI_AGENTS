# ClientSideFeatureGateTrustAudit

Flags security- or billing-sensitive feature gates that are enforced only on the client, letting a modified client bypass them entirely.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
