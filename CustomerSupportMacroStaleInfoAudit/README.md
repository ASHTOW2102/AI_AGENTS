# CustomerSupportMacroStaleInfoAudit

Flags support canned-response macros that are still in active use but reference deprecated features or outdated pricing, risking agents sending customers wrong information.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
