# SearchIndexAliasSwapAudit

Flags search index alias swaps performed without first validating the new index's document count against the old one, risking silent promotion of an incomplete reindex.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
