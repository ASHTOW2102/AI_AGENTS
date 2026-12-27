# RateLimitHeaderClientBackoffIgnoredAudit

Flags internal clients that ignore the Retry-After header on 429 responses and retry too soon, worsening the overload that triggered the 429 in the first place.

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
