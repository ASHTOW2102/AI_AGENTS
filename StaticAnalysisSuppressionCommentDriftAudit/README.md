# StaticAnalysisSuppressionCommentDriftAudit

Flags static-analysis suppression comments that silence a finding with no justification on record, especially ones suppressing a critical-severity rule.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
