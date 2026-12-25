# WebFormAutofillSensitiveFieldAudit

Flags sensitive form fields (SSNs, card numbers, one-time codes) that leave browser autocomplete enabled, especially on forms typically filled out on shared or public devices.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
