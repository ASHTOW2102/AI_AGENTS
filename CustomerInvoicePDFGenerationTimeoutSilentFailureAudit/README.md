# CustomerInvoicePDFGenerationTimeoutSilentFailureAudit

Flags customer invoice PDF generation jobs that can time out on large invoices without surfacing the failure back to the billing system, leaving the invoice marked as sent when no PDF was ever produced.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
