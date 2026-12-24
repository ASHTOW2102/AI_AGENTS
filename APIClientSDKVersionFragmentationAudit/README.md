# APIClientSDKVersionFragmentationAudit

Flags APIs still serving meaningful traffic from ancient client SDK versions, which blocks deprecating old server-side compatibility shims.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
