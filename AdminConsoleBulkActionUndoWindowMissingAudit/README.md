# AdminConsoleBulkActionUndoWindowMissingAudit

Flags destructive admin console bulk actions that execute immediately with no undo window, turning a misclick into an irreversible mass change.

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
