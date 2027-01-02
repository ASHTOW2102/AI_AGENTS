# DataAnonymizationJobLeavesJoinableQuasiIdentifiersAudit

Flags data anonymization jobs that strip only direct identifiers like name and email while leaving quasi-identifiers such as birth date, zip code, and gender intact, which remain joinable against other datasets to re-identify individuals.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
