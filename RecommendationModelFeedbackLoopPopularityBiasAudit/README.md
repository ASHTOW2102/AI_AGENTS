# RecommendationModelFeedbackLoopPopularityBiasAudit

Flags recommendation models retrained on their own click logs without exposure bias correction, which compounds popularity bias in a feedback loop over successive retrains.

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
