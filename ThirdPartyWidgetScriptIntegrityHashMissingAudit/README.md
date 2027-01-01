# ThirdPartyWidgetScriptIntegrityHashMissingAudit

Flags third-party widget scripts embedded via a script tag with no subresource integrity hash pinned, especially when the widget is loaded on the checkout page, letting a compromised third-party CDN inject arbitrary code into a payment flow.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
