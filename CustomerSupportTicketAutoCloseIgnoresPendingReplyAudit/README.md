# CustomerSupportTicketAutoCloseIgnoresPendingReplyAudit

Flags customer support ticket auto-close automation that closes tickets purely on a customer inactivity timer, without checking whether the ticket is actually waiting on an agent's reply rather than the customer's, closing tickets the company itself hadn't answered yet.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
