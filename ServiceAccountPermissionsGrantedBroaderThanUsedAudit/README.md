# ServiceAccountPermissionsGrantedBroaderThanUsedAudit

Flags service accounts whose granted permission scope is broader than what its observed API call history actually uses, and which has never been reviewed against that usage, leaving an unnecessarily wide blast radius if the credential is ever compromised.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
