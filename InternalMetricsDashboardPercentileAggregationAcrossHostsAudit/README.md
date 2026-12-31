# InternalMetricsDashboardPercentileAggregationAcrossHostsAudit

Flags monitoring dashboards that average per-host percentile latency values across hosts, a mathematically invalid aggregation that hides which specific hosts are struggling.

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
