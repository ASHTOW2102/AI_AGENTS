# DatabaseQueryPlanRegressionAfterStatsStaleAudit

Flags database queries whose underlying table statistics have gone stale past the auto-analyze threshold, risking the query planner picking a regressed plan, especially dangerous for queries that run on a latency-sensitive hot path.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
