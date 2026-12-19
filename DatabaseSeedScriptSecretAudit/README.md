# DatabaseSeedScriptSecretAudit

Flags database seed/fixture scripts that insert real-looking credentials or API keys instead of clearly fake placeholder values.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
