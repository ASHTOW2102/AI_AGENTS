# ScheduledReportEmailAttachmentSizeLimitSilentDropAudit

Flags scheduled report emails whose attachment can grow past the outbound mail server's size limit, where the mail server silently drops the attachment instead of bouncing, and the failure is never reported back to the recipient or job owner.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
