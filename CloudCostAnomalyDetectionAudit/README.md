# CloudCostAnomalyDetectionAudit

Flags cloud accounts with no cost anomaly detection configured, so a runaway resource or abuse incident is caught only when the bill arrives.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
