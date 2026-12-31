# APIRequestSignatureClockSkewToleranceTooWideAudit

Flags HMAC-signed API request validation that accepts an overly wide timestamp tolerance, extending a captured signed request's effective replay window far beyond actual clock drift.

## Usage

```python
from agent import audit

findings = audit([...])
```

Each finding is a dict with `severity` (`"high"`, `"medium"`, or `"low"`) and `issue` keys.

## Tests

```bash
python -m unittest discover -s tests
```
