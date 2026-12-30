# WebApplicationFirewallRuleBypassViaEncodingAudit

Flags WAF rule sets that pattern-match on raw request bodies without normalizing common encodings first, letting a re-encoded payload slip through undetected.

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
