# APIClientRetryWithoutJitterThunderingHerdAudit

Flags API client retry implementations that use a fixed retry interval with no random jitter, which synchronizes across a fleet of identically configured clients into a thundering herd against the upstream service.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
