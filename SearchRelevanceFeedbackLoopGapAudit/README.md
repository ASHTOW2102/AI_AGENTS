# SearchRelevanceFeedbackLoopGapAudit

Flags search ranking configurations with no click or conversion feedback loop, so ranking quality never improves and a high zero-result rate goes unaddressed.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
