# ThirdPartyPixelDataSharingConsentGapAudit

Flags third-party tracking pixels that fire before the visitor has given consent, especially ones sharing PII in a jurisdiction where that is regulated.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
