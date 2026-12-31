# APIGatewayJWTAlgorithmConfusionAcceptedAudit

Flags JWT verification configurations that accept both asymmetric and symmetric signing algorithms for the same key, enabling an algorithm-confusion forgery attack.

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
