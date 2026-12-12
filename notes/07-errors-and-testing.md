# 07 · Errors, Exception Handling and Testing

> **Original notebooks & files:** [`07-Errors and Exception Handling/`](../07-Errors%20and%20Exception%20Handling/)
> [Index](README.md) · **Previous:** [06 · Modules](06-modules-and-packages.md) · **Next:** [08 · Milestone 2](08-milestone-2-blackjack.md)

## Syntax errors vs exceptions

| | Syntax error | Exception |
|---|---|---|
| When | before the code runs (while parsing) | while the code runs |
| Example | a missing `:` or a bad indent | `1 / 0`, `int("x")`, `d["missing"]` |
| Catchable? | no (fix the code) | yes, with `try` |

Common built-in exceptions: `ValueError` (right type, bad value), `TypeError` (wrong type), `KeyError`, `IndexError`, `FileNotFoundError`, `ZeroDivisionError` and `AttributeError`.

## `try` / `except` / `else` / `finally`

```mermaid
flowchart TD
    T["try: risky code"] -->|no exception| E["else: runs only on success"]
    T -->|exception matches| X["except: handle it"]
    T -->|exception doesn't match| P["propagates upward<br/>(after finally)"]
    E --> F["finally: ALWAYS runs<br/>(clean-up)"]
    X --> F
    F --> N([continue])
```

```python
def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        return None
    except TypeError as exc:                 # `as` gives you the exception object
        raise ValueError(f"numbers only: {exc}") from exc   # chain, don't swallow
    else:
        return round(result, 2)
    finally:
        pass                                 # e.g. close a connection

assert safe_divide(10, 4) == 2.5
assert safe_divide(1, 0) is None
```

### Rules that save you pain

1. **Catch the narrowest exception you can.** Never write a bare `except:`. It even catches Ctrl+C (`KeyboardInterrupt`).
2. **Don't silently swallow errors.** At the very least, log them.
3. **Keep the `try` block small**: wrap only the line that can fail.
4. Use `raise ... from exc` to keep the original cause in the traceback.

## Re-asking until the input is valid (a classic exercise)

```py
def ask_int(prompt: str) -> int:
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("That's not a whole number, try again.")
```

## Custom exceptions

```python
class InsufficientFunds(Exception):
    """Raised when a withdrawal exceeds the balance."""

def withdraw(balance: float, amount: float) -> float:
    if amount > balance:
        raise InsufficientFunds(f"need {amount - balance:.2f} more")
    return balance - amount

try:
    withdraw(10, 25)
except InsufficientFunds as e:
    assert str(e) == "need 15.00 more"
```

### 🆕 Since 3.11: notes and exception groups

```python
try:
    try:
        int("abc")
    except ValueError as e:
        e.add_note("while parsing row 42 of input.csv")   # extra context shown in the traceback
        raise
except ValueError as e:
    assert e.__notes__ == ["while parsing row 42 of input.csv"]

# Several errors at once (e.g. from parallel tasks), handled with except*:
try:
    raise ExceptionGroup("batch failed", [ValueError("bad"), KeyError("missing")])
except* ValueError as group:
    value_errors = group.exceptions
except* KeyError:
    pass
assert len(value_errors) == 1
```

---

## Testing

The original course covers `pylint` and `unittest`. Both still exist, but in 2026 most projects use **`pytest`** for tests and **`ruff`** for linting.

```mermaid
flowchart LR
    Code["your code"] --> Lint["ruff check<br/>style + bugs"] --> Format["ruff format"] --> Types["mypy / pyright<br/>(optional)"] --> Test["pytest"]
    Test --> CI["CI on every push"]
```

| Tool | Then (2018) | Now |
|---|---|---|
| Linter | `pylint` | **`ruff`** (Rust, much faster, replaces flake8, isort and most of pylint) |
| Formatter | – | **`ruff format`** or `black` |
| Test runner | `unittest` | **`pytest`** (plain `assert`, fixtures, rich failure messages) |
| Type checker | – | `mypy`, `pyright` |

### The same test, two ways

```python
# cap.py
def cap_text(text: str) -> str:
    return text.title()
```

```python
# test_cap.py — unittest style (standard library, class-based)
import io
import unittest

class TestCap(unittest.TestCase):
    def test_one_word(self):
        self.assertEqual(cap_text("python"), "Python")
    def test_multiple_words(self):
        self.assertEqual(cap_text("monty python"), "Monty Python")

result = unittest.TextTestRunner(stream=io.StringIO()).run(
    unittest.defaultTestLoader.loadTestsFromTestCase(TestCap))
assert result.wasSuccessful()
```

```py
# test_cap.py — pytest style (preferred): plain functions + assert
import pytest
from cap import cap_text

def test_one_word():
    assert cap_text("python") == "Python"

@pytest.mark.parametrize("raw, expected", [
    ("monty python", "Monty Python"),
    ("monty's python", "Monty's Python"),   # str.title() FAILS this one (gives "Monty'S Python")
])
def test_multiple_words(raw, expected):
    assert cap_text(raw) == expected
# $ pytest -q
```

> That second case is exactly what the course demonstrates: `str.title()` capitalises after apostrophes. The fix is `string.capwords(text)`. Writing a test that fails first, then fixing the code, is test-driven development (TDD) in a nutshell.

```python
import string
assert "monty's python".title() == "Monty'S Python"      # the bug
assert string.capwords("monty's python") == "Monty's Python"   # the fix
```

## Self-check

1. In what order do `try`, `except`, `else` and `finally` run on success? On failure?
2. Why is a bare `except:` bad?
3. Name two advantages of pytest over unittest.

<details><summary>Answers</summary>

1. Success: try → else → finally. Failure: try (up to the error) → the matching except → finally.
2. It catches everything, including `KeyboardInterrupt` and `SystemExit`, and hides real bugs.
3. Plain `assert` with detailed failure output, fixtures, parametrisation, and no class boilerplate.
</details>
