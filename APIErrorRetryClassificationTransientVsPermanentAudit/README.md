# APIErrorRetryClassificationTransientVsPermanentAudit

Flags API clients that apply the same automatic retry logic to permanent errors as to transient ones, wasting retry budget on requests that will never succeed.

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
