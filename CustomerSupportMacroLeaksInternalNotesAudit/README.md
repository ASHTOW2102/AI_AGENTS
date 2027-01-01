# CustomerSupportMacroLeaksInternalNotesAudit

Flags customer support canned-response macros that include an internal-notes placeholder field, risking internal commentary being sent directly to the customer if an agent forgets to remove it before sending.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
