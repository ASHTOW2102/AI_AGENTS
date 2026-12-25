# AdminAPIKeyHardcodedInMobileAppAudit

Flags mobile apps that embed an admin- or write-scoped API key directly in client code, where any attacker with the APK or IPA can extract and reuse it.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
