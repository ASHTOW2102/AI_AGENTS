# CustomerChurnRiskSignalIgnoredAudit

Flags accounts showing a sharp usage decline with no active retention play in motion, especially high-value accounts where the churn risk is going unaddressed.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
