# ServiceMeshRetryBudgetExhaustionAudit

Flags service mesh retry policies with no retry budget cap, which lets automatic retries amplify request volume into the very outage they were meant to absorb.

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
