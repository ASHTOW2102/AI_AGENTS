# BrowserExtensionContentScriptBroadHostPermissionAudit

Flags browser extensions that request content-script injection on all URLs when their stated functionality only needs a narrow set of domains.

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
