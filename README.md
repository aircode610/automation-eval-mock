# automation-eval-mock

A minimal Python project with calculator, validator, and formatter modules. Used for CI/automation evaluation.

## Structure

```
src/
  calculator.py   basic math ops (add, subtract, multiply, divide)
  validator.py    input validation helpers
  formatter.py    output formatting helpers
tests/
  test_calculator.py
  test_validator.py
  test_formatter.py
```

## Setup

```bash
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

## Run tests

```bash
pytest tests/ -v
```

## Lint

```bash
flake8 src/ tests/
```

## CI

GitHub Actions runs lint + tests on every push and pull request.
