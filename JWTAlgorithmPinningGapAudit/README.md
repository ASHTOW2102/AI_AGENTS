# JWTAlgorithmPinningGapAudit

Flags JWT verification code that accepts the algorithm named in the token header instead of pinning an expected algorithm, enabling alg-confusion attacks (e.g. RS256 downgraded to HS256).

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
