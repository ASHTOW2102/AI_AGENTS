# CustomerSupportTicketAutoCloseResponseGapAudit

Flags support tickets that got auto-closed for inactivity without the customer ever confirming resolution, especially when the customer's own message was the last one left unanswered.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
