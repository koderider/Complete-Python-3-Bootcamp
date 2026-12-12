# 03 · Methods and Functions

> **Original notebooks:** [`03-Methods and Functions/`](../03-Methods%20and%20Functions/)
> [Index](README.md) · **Previous:** [02 · Statements](02-statements.md) · **Next:** [04 · Milestone 1](04-milestone-1-tic-tac-toe.md)

- A **method** is a function that belongs to an object: `"abc".upper()`, `my_list.append(4)`.
- A **function** is a reusable, named block of code: `len(x)`, or one you write with `def`.

Explore what an object can do with `dir(obj)` and `help(obj.method)`. In Jupyter, press Tab after `obj.` to autocomplete, and Shift+Tab to see the docs.

## Anatomy of a function

```python
def greet(name: str, greeting: str = "Hello") -> str:
    """Return a greeting for name.   <- docstring: shown by help()"""
    return f"{greeting}, {name}!"

assert greet("Ada") == "Hello, Ada!"
assert greet("Ada", greeting="Hi") == "Hi, Ada!"   # keyword argument
```

```text
def greet(name: str, greeting: str = "Hello") -> str:
    │      │          │                         └── return type hint
    │      │          └── parameter with a default value
    │      └── required parameter (with a type hint)
    └── function name, in snake_case
```

> **`print` vs `return`:** `print` shows a value to a human; `return` hands it back to the code that called the function. A function with no `return` returns `None`.

## ⚠️ The mutable default argument trap

```python
def add_item_bad(item, bucket=[]):     # the [] is created ONCE, when def runs
    bucket.append(item)
    return bucket

add_item_bad(1)
assert add_item_bad(2) == [1, 2]       # surprise! state leaks between calls

def add_item(item, bucket=None):       # ✅ the correct pattern
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket

add_item(1)
assert add_item(2) == [2]
```

## `*args` and `**kwargs`

```python
def report(title, *args, sep=" | ", **kwargs):
    # args   -> tuple of extra positional arguments
    # kwargs -> dict of extra keyword arguments
    parts = [title, *map(str, args), *(f"{k}={v}" for k, v in kwargs.items())]
    return sep.join(parts)

assert report("run", 1, 2, status="ok") == "run | 1 | 2 | status=ok"

values = [1, 2]
options = {"status": "ok"}
assert report("run", *values, **options) == "run | 1 | 2 | status=ok"   # unpacking at the call site
```

### Full parameter order (modern)

```text
def f(pos_only, /, normal, *args, kw_only, **kwargs)
                ▲                ▲
   everything before / is        everything after * (or *args)
   positional-only (3.8+)        must be passed by keyword
```

```python
def connect(host, /, port=443, *, timeout=10):
    return host, port, timeout

assert connect("example.com", 8080, timeout=5) == ("example.com", 8080, 5)
# connect(host="x")       -> TypeError: host is positional-only
# connect("x", 80, 5)     -> TypeError: timeout is keyword-only
```

Keyword-only arguments (after `*`) are a cheap way to make call sites readable: `connect("x", timeout=5)` can't be misread.

## Lambda, `map` and `filter`

A `lambda` is a small, anonymous, single-expression function. It's most useful as a **key** function:

```python
people = [("ada", 36), ("alan", 41), ("grace", 30)]
by_age = sorted(people, key=lambda p: p[1])
assert by_age[0] == ("grace", 30)

assert list(map(lambda x: x * 2, [1, 2, 3])) == [2, 4, 6]
assert list(filter(lambda x: x % 2, [1, 2, 3, 4])) == [1, 3]

# In modern Python, comprehensions usually read better than map/filter + lambda:
assert [x * 2 for x in [1, 2, 3]] == [2, 4, 6]
assert [x for x in [1, 2, 3, 4] if x % 2] == [1, 3]
```

> `map` and `filter` return **lazy iterators** in Python 3. Wrap them in `list()` to see the values, and note that you can only loop over them once.

## Scope: the LEGB rule

When Python looks up a name, it searches four scopes in this order and stops at the first match:

```mermaid
flowchart LR
    L["<b>L</b>ocal<br/>inside the current function"] --> E["<b>E</b>nclosing<br/>outer function(s)"] --> G["<b>G</b>lobal<br/>module level"] --> B["<b>B</b>uilt-in<br/>len, print, ..."]
```

```python
x = "global"

def outer():
    x = "enclosing"
    def inner():
        return x           # not local, so found in the enclosing scope
    return inner()

assert outer() == "enclosing"

counter = 0
def bump():
    global counter         # rebinding a global needs `global`...
    counter += 1
bump()
assert counter == 1

def make_counter():
    count = 0
    def step():
        nonlocal count     # ...and rebinding an enclosing variable needs `nonlocal`
        count += 1
        return count
    return step

step = make_counter()
step()
assert step() == 2
```

> **Design advice:** avoid `global`. Pass values in as arguments and `return` results. Functions that don't touch outside state are easier to test.

## Practice problems (original set)

Try each one before opening the solution.

| # | Problem | Example |
|---|---|---|
| 1 | `lesser_of_two_evens(a, b)`: if both are even return the smaller one, otherwise the larger | `(2, 4) → 2`, `(2, 5) → 5` |
| 2 | `has_33(nums)`: does the list contain a 3 directly next to another 3? | `[1, 3, 3] → True` |
| 3 | `spy_game(nums)`: do 0, 0 and 7 appear in that order (not necessarily adjacent)? | `[1, 0, 2, 0, 4, 7] → True` |
| 4 | `count_primes(n)`: how many primes are ≤ n? | `100 → 25` |
| 5 | `is_pangram(text)`: does the text use every letter a–z? | |

<details><summary>Solutions</summary>

```python
import string

def lesser_of_two_evens(a, b):
    return min(a, b) if a % 2 == 0 and b % 2 == 0 else max(a, b)

def has_33(nums):
    return any(a == b == 3 for a, b in zip(nums, nums[1:]))

def spy_game(nums):
    code = iter(nums)
    return all(target in code for target in (0, 0, 7))   # `in` consumes the iterator

def count_primes(n):
    if n < 2:
        return 0
    sieve = [True] * (n + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = [False] * len(range(i * i, n + 1, i))
    return sum(sieve)

def is_pangram(text):
    return set(string.ascii_lowercase) <= set(text.lower())

assert lesser_of_two_evens(2, 4) == 2 and lesser_of_two_evens(2, 5) == 5
assert has_33([1, 3, 3]) and not has_33([3, 1, 3])
assert spy_game([1, 0, 2, 0, 4, 7]) and not spy_game([1, 7, 2, 0, 4, 0])
assert count_primes(100) == 25
assert is_pangram("The quick brown fox jumps over the lazy dog")
```
</details>

## Self-check

1. Why is `def f(x=[])` dangerous?
2. In `def f(a, *, b)`, how must `b` be passed?
3. Which keyword lets an inner function rebind a variable of its outer function?

<details><summary>Answers</summary>

1. The default list is created once and shared by every call.
2. By keyword: `f(1, b=2)`.
3. `nonlocal`.
</details>
