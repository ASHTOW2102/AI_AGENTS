# TerraformStateLockTimeoutConcurrentApplyAudit

Flags Terraform CI pipelines whose state lock timeout is shorter than the typical apply duration, risking lock acquisition failures on concurrent runs.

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
