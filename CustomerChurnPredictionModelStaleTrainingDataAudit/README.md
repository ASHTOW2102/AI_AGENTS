# CustomerChurnPredictionModelStaleTrainingDataAudit

Flags customer churn prediction models whose training data is older than the refresh policy allows, especially when the model's output automatically drives a retention offer, risking offers tuned to outdated customer behavior.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
