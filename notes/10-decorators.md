# 10 · Decorators

> **Original notebooks:** [`10-Python Decorators/`](../10-Python%20Decorators/)
> [Index](README.md) · **Previous:** [09 · Built-ins](09-built-in-functions.md) · **Next:** [11 · Generators](11-generators.md)

A **decorator** takes a function, wraps it in extra behaviour, and returns the wrapped version. The `@` syntax is just shorthand:

```text
@timer                     is exactly the same as      def slow(): ...
def slow(): ...                                         slow = timer(slow)
```

## The three ideas that make decorators possible

```mermaid
flowchart LR
    A["1 · Functions are objects<br/>assign, pass, return them"] --> B["2 · Functions can be<br/>defined inside functions"] --> C["3 · Inner functions remember<br/>outer variables (closures)"] --> D["= decorators"]
```

```python
def shout(text):
    return text.upper()

yell = shout                        # 1. functions are objects
assert yell("hi") == "HI"

def apply(func, value):             # ...so they can be passed as arguments
    return func(value)
assert apply(shout, "ok") == "OK"

def make_multiplier(n):             # 2 + 3. an inner function that remembers n
    def multiply(x):
        return x * n
    return multiply
assert make_multiplier(3)(5) == 15
```

## Writing a decorator

```mermaid
sequenceDiagram
    participant Caller
    participant Wrapper as wrapper (added behaviour)
    participant Original as original function
    Caller->>Wrapper: greet("Ada")
    Wrapper->>Wrapper: before: e.g. start a timer
    Wrapper->>Original: func(*args, **kwargs)
    Original-->>Wrapper: result
    Wrapper->>Wrapper: after: e.g. log the duration
    Wrapper-->>Caller: result
```

```python
import functools
import time

def timer(func):
    @functools.wraps(func)                  # ✅ keeps func.__name__, docstring, etc.
    def wrapper(*args, **kwargs):           # accepts any signature
        start = time.perf_counter()
        result = func(*args, **kwargs)
        wrapper.last_duration = time.perf_counter() - start
        return result                       # ⚠️ don't forget to return the result!
    return wrapper

@timer
def greet(name: str) -> str:
    """Say hello."""
    return f"Hello, {name}"

assert greet("Ada") == "Hello, Ada"
assert greet.__name__ == "greet" and greet.__doc__ == "Say hello."   # thanks to wraps
assert greet.last_duration >= 0
```

> **Outdated in the original:** the course's decorator examples skip `functools.wraps`. Without it, every decorated function reports its name as `wrapper`, which breaks debugging, docs and test frameworks. Always use it.

## Decorators that take arguments

This needs one more layer: a function that *returns* a decorator.

```python
def retry(times: int):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except ConnectionError:
                    if attempt == times:
                        raise
        return wrapper
    return decorator

calls = {"n": 0}

@retry(times=3)
def flaky():
    calls["n"] += 1
    if calls["n"] < 3:
        raise ConnectionError
    return "ok"

assert flaky() == "ok" and calls["n"] == 3
```

## Decorators you'll actually use

| Decorator | From | Does |
|---|---|---|
| `@functools.cache` / `@lru_cache` | stdlib | memoise results |
| `@property` | built-in | turn a method into a computed attribute |
| `@staticmethod` / `@classmethod` | built-in | methods that don't need `self` / that receive the class |
| `@dataclass` | `dataclasses` | generate `__init__`, `__repr__` and `__eq__` |
| `@contextlib.contextmanager` | stdlib | turn a generator into a `with` block |
| `@pytest.fixture`, `@pytest.mark.parametrize` | pytest | test setup |
| `@app.get("/")` | web frameworks (FastAPI, Flask) | route URLs to functions |

```python
from functools import cache

@cache
def fib(n: int) -> int:
    return n if n < 2 else fib(n - 1) + fib(n - 2)

assert fib(100) == 354224848179261915075     # instant; without @cache this would never finish
```

## Self-check

1. Rewrite `@d` above `def f(): ...` without the `@` syntax.
2. Why use `*args, **kwargs` in a wrapper?
3. What happens if a wrapper forgets to `return func(...)`?

<details><summary>Answers</summary>

1. `f = d(f)`.
2. So the wrapper accepts whatever arguments the decorated function takes.
3. The decorated function always returns `None`.
</details>
