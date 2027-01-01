# ScheduledCacheWarmJobRaceWithDeploymentAudit

Flags scheduled cache warming jobs that run on a fixed schedule independent of the deployment pipeline, especially when the cache is keyed by build version, risking the job warming entries for a version that a concurrent deploy is about to replace.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
