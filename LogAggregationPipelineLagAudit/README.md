# LogAggregationPipelineLagAudit

Flags log aggregation pipelines whose ingestion lag exceeds the threshold needed for timely alerting.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
