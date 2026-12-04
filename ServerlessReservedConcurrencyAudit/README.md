# ServerlessReservedConcurrencyAudit

Flags serverless functions with no reserved concurrency limit, allowing a single function to consume the entire account-wide concurrency pool and starve other functions.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
