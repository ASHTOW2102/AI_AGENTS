# DatabaseConnectionStringCredentialInCodeHistoryAudit

Flags repositories where a database credential was once committed and later removed from the tree, but is still retrievable from git history and was never rotated.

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
