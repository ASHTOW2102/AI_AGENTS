# CheckoutPageScriptIntegrityGapAudit

Flags third-party scripts loaded on a page without a subresource integrity hash, letting a compromised CDN inject arbitrary code.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
