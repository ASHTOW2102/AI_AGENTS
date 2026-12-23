# EmailBounceRateSuppressionGapAudit

Flags email campaigns with a rising hard-bounce rate that are not auto-suppressing those addresses, which drags down sender reputation and deliverability for every subsequent send.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
