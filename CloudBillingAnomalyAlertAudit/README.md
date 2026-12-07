# CloudBillingAnomalyAlertAudit

Flags cloud accounts with daily spend that has spiked beyond the configured anomaly ratio relative to the trailing average, with no billing anomaly alert configured to catch it.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
