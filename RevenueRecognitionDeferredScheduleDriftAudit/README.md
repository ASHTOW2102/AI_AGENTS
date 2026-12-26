# RevenueRecognitionDeferredScheduleDriftAudit

Flags deferred-revenue recognition schedules whose term no longer matches the actual contract term, especially after a contract amendment, causing revenue to be recognized on the wrong cadence.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
