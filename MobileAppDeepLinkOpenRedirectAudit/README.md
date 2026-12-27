# MobileAppDeepLinkOpenRedirectAudit

Flags deep link handlers that open an unvalidated URL parameter in an in-app WebView without an allowlist check, enabling phishing or token theft via a crafted link.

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
