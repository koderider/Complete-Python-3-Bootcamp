# 17 · Advanced Objects and Data Structures

> **Original notebooks:** [`17-Advanced Python Objects and Data Structures/`](../17-Advanced%20Python%20Objects%20and%20Data%20Structures/)
> [Index](README.md) · **Previous:** [16 · Email](16-emailing-with-python.md) · **Next:** [18 · Milestone 3](18-milestone-3-capstone.md)

A deeper tour of methods on the core types, plus copying and context managers.

## Numbers

```python
assert hex(255) == "0xff" and bin(5) == "0b101" and oct(8) == "0o10"
assert int("ff", 16) == 255 and int("101", 2) == 5     # parse in any base
assert pow(2, 10) == 1024 and pow(2, 10, 1000) == 24    # 3-arg pow = modular exponent
assert abs(-3.5) == 3.5
assert round(3.14159, 2) == 3.14 and round(1234, -2) == 1200
assert (255).bit_length() == 8
```

## Strings

```python
s = "hello world"
assert s.capitalize() == "Hello world" and s.title() == "Hello World"
assert s.count("o") == 2 and s.find("o") == 4 and s.find("z") == -1
assert s.center(15, "*") == "**hello world**"
assert "abc123".isalnum() and "abc".isalpha() and "123".isdigit()
assert "  x ".isspace() is False and "Hi".istitle()
assert "a\tb".expandtabs(4) == "a   b"
assert "a-b-c".partition("-") == ("a", "-", "b-c")
assert "ID_42".removeprefix("ID_") == "42"               # 3.9+
```

| Want to… | Use |
|---|---|
| test the type of content | `isdigit` `isalpha` `isalnum` `isspace` `islower` `isupper` |
| find or count | `find` (returns -1) · `index` (raises) · `count` · `startswith` / `endswith` (accept a tuple) |
| change | `replace` `strip` `lstrip` `rstrip` `removeprefix` `removesuffix` |
| split | `split` `rsplit` `splitlines` `partition` |
| case | `lower` `upper` `title` `capitalize` `swapcase` `casefold` (for case-insensitive compares) |

## Sets

```mermaid
flowchart LR
    subgraph A["a = {1, 2, 3}"]
    end
    subgraph B["b = {3, 4}"]
    end
    A -- "a | b  union" --> U["{1, 2, 3, 4}"]
    A -- "a & b  intersection" --> I["{3}"]
    A -- "a - b  difference" --> D["{1, 2}"]
    A -- "a ^ b  symmetric difference" --> X["{1, 2, 4}"]
```

| Operator | Method | In-place version |
|---|---|---|
| `a \| b` | `a.union(b)` | `a \|= b` / `update` |
| `a & b` | `a.intersection(b)` | `a &= b` / `intersection_update` |
| `a - b` | `a.difference(b)` | `a -= b` / `difference_update` |
| `a ^ b` | `a.symmetric_difference(b)` | `a ^= b` / `symmetric_difference_update` |
| `a <= b` | `a.issubset(b)` | |
| `a >= b` | `a.issuperset(b)` | |
| – | `a.isdisjoint(b)` | |

```python
a, b = {1, 2, 3}, {3, 4}
assert (a | b, a & b, a - b, a ^ b) == ({1, 2, 3, 4}, {3}, {1, 2}, {1, 2, 4})
a.discard(99)          # no error if missing...
try:
    a.remove(99)       # ...but remove() raises KeyError
except KeyError:
    pass
assert {1, 2} <= {1, 2, 3} and {1}.isdisjoint({2})
```

## Dictionaries

```python
prices = {"apple": 1.2, "pear": 0.8, "fig": 2.5}
cheap = {k: v for k, v in prices.items() if v < 2}      # dict comprehension
assert cheap == {"apple": 1.2, "pear": 0.8}

inverted = {v: k for k, v in prices.items()}
assert inverted[0.8] == "pear"

counts = {}
for ch in "banana":
    counts[ch] = counts.get(ch, 0) + 1                   # or collections.Counter
assert counts == {"b": 1, "a": 3, "n": 2}

cfg = {}
cfg.setdefault("retries", 3)                             # set only if missing
assert cfg == {"retries": 3}

keys = prices.keys()                                     # a live VIEW, not a copy
prices["kiwi"] = 0.5
assert "kiwi" in keys
```

## Lists, and the copying trap

```python
nums = [3, 1, 2]
nums.extend([5]); nums.insert(1, 9)
assert nums == [3, 9, 1, 2, 5] and nums.index(2) == 3 and nums.count(9) == 1
nums.reverse()
assert nums == [5, 2, 1, 9, 3]
```

```mermaid
flowchart LR
    subgraph assign["b = a  (alias)"]
        a1["a"] --> o1["[[1, 2], 3]"]
        b1["b"] --> o1
    end
    subgraph shallow["b = a.copy()  (shallow)"]
        a2["a"] --> o2["outer list"]
        b2["b"] --> o3["new outer list"]
        o2 --> inner["[1, 2] shared!"]
        o3 --> inner
    end
    subgraph deep["b = copy.deepcopy(a)"]
        a3["a"] --> o4["outer + inner"]
        b3["b"] --> o5["new outer + new inner"]
    end
```

```python
import copy

a = [[1, 2], 3]
alias = a
shallow = a.copy()            # same as a[:] or list(a)
deep = copy.deepcopy(a)

a[0].append(99)
assert alias[0] == [1, 2, 99]       # same object
assert shallow[0] == [1, 2, 99]     # inner list is shared!
assert deep[0] == [1, 2]            # fully independent

grid = [[0] * 3] * 3                # ⚠️ three references to ONE row
grid[0][0] = 1
assert grid == [[1, 0, 0]] * 3
grid = [[0] * 3 for _ in range(3)]  # ✅ three separate rows
```

## Context managers (`with`)

`with` guarantees clean-up (closing files, releasing locks, committing transactions) even when an exception is raised.

```mermaid
flowchart LR
    W["with X as x:"] --> En["X.__enter__()<br/>acquire"] --> Body["your block"] --> Ex["X.__exit__()<br/>release, ALWAYS"]
    Body -. exception .-> Ex
```

```python
from contextlib import contextmanager, suppress
import time

@contextmanager
def timed(label: str, results: dict):
    start = time.perf_counter()
    try:
        yield                                     # your block runs here
    finally:
        results[label] = time.perf_counter() - start

results = {}
with timed("work", results):
    sum(range(10_000))
assert "work" in results

with suppress(FileNotFoundError):                 # tidy "ignore this one error"
    open("/definitely/missing.txt")

class Resource:                                   # the class-based equivalent
    def __enter__(self):
        self.open = True
        return self
    def __exit__(self, exc_type, exc, tb):
        self.open = False
        return False                              # False = don't suppress exceptions

with Resource() as r:
    assert r.open
assert not r.open
```

Since 3.10 you can group several context managers in parentheses:

```py
with (
    open("in.txt", encoding="utf-8") as src,
    open("out.txt", "w", encoding="utf-8") as dst,
):
    dst.write(src.read())
```
