# IncidentPostmortemActionItemStalenessAudit

Flags postmortem action items left open for months, especially ones explicitly meant to prevent the same incident from recurring.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
