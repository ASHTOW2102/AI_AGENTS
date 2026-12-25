# DataPipelineLateArrivingDataSilentDropAudit

Flags batch pipelines that silently drop records which arrive after a time window has already closed, which is especially costly when the pipeline feeds billing calculations.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
