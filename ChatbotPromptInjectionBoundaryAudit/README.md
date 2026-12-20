# ChatbotPromptInjectionBoundaryAudit

Flags chatbot system-prompt assembly that concatenates untrusted user or document content directly next to instructions with no delimiter, making prompt injection easier.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
