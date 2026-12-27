# DataRetentionLegalHoldOverrideGapAudit

Flags records under active legal hold that remain eligible for automatic deletion by the standard retention policy.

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
