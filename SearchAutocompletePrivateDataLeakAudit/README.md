# SearchAutocompletePrivateDataLeakAudit

Flags search autocomplete indexes that pull suggestion terms from every user's records without filtering by the requester's own permissions, which can leak the existence of private records to other users.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
