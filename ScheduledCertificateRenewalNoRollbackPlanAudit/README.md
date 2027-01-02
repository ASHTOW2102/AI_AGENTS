# ScheduledCertificateRenewalNoRollbackPlanAudit

Flags scheduled TLS certificate renewal jobs that run fully automated with no defined rollback path to the prior certificate, risking an extended outage if the newly issued certificate is misconfigured or rejected by clients.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
