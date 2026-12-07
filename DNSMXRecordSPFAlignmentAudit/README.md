# DNSMXRecordSPFAlignmentAudit

Flags domains whose SPF record does not include the mail server host referenced by their MX records, causing legitimate mail to fail SPF alignment checks.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
