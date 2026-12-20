# OutboundEmailSPFAlignmentAudit

Flags sending domains whose SPF record does not include the mail service actually being used to send, which drives deliverability failures and makes spoofing easier to not get flagged.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
