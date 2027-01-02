# ServerlessColdStartTimeoutMaskedAsErrorAudit

Flags serverless functions whose cold-start latency can exceed the calling client's request timeout, so a cold invocation is reported to the client as a generic error rather than a slow-start condition, especially when the client blindly retries it as transient.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
