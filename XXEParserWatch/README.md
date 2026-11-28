# XXEParserWatch

Flags XML parsers with external entity expansion enabled, allowing XXE attacks that read local files or trigger SSRF through crafted XML input.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
