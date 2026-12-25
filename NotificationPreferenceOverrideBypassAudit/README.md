# NotificationPreferenceOverrideBypassAudit

Flags notification campaigns, especially marketing ones, that send through a channel without first checking whether the recipient opted out of it.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
