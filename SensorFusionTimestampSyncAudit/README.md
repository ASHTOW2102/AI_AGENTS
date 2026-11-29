# SensorFusionTimestampSyncAudit

Flags sensor fusion pipelines whose maximum observed timestamp skew between sensors exceeds the fusion algorithm's own tolerance, risking misregistered measurements.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
