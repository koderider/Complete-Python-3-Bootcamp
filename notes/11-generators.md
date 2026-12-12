# 11 · Iterators and Generators

> **Original notebooks:** [`11-Python Generators/`](../11-Python%20Generators/)
> [Index](README.md) · **Previous:** [10 · Decorators](10-decorators.md) · **Next:** [12 · Advanced modules](12-advanced-modules.md)

## Iterable vs iterator

| | Iterable | Iterator |
|---|---|---|
| What | something you *can* loop over | the object that *does* the looping |
| Examples | `list`, `str`, `dict`, `range`, a file | the result of `iter(list)`, a generator, `map(...)` |
| Protocol | has `__iter__` | has `__iter__` **and** `__next__` |
| Reusable? | yes, every `for` starts fresh | no, it's exhausted after one pass |

```python
word = "hi"
it = iter(word)                  # get an iterator from an iterable
assert next(it) == "h"
assert next(it) == "i"
try:
    next(it)
except StopIteration:            # this is how a for loop knows when to stop
    pass
```

## Generators: lazy sequences

A function containing `yield` returns a **generator**. Each `next()` runs the function up to the next `yield`, then **pauses** it, keeping all its local variables intact.

```mermaid
sequenceDiagram
    participant Caller
    participant Gen as countdown(3)
    Caller->>Gen: next()
    Gen-->>Caller: yield 3 (paused)
    Caller->>Gen: next()
    Gen-->>Caller: yield 2 (paused)
    Caller->>Gen: next()
    Gen-->>Caller: yield 1 (paused)
    Caller->>Gen: next()
    Gen-->>Caller: StopIteration (function returned)
```

```python
def countdown(n):
    while n > 0:
        yield n
        n -= 1

assert list(countdown(3)) == [3, 2, 1]
```

## Why bother? Memory.

```python
import sys

squares_list = [n * n for n in range(1_000_000)]     # builds every value now
squares_gen = (n * n for n in range(1_000_000))      # a generator EXPRESSION: () not []

assert sys.getsizeof(squares_gen) < 1_000             # a tiny, constant size...
assert sys.getsizeof(squares_list) > 1_000_000        # ...vs megabytes
assert sum(squares_gen) == sum(squares_list)
```

Use generators for large or **infinite** streams: log files, paginated API results, sensor feeds. They're also the building block of data pipelines:

```python
def read_lines(lines):
    for line in lines:
        yield line.strip()

def non_empty(lines):
    return (l for l in lines if l)

def parse(lines):
    for l in lines:
        name, value = l.split("=")
        yield name, int(value)

raw = ["a=1\n", "\n", "b=2\n"]
assert dict(parse(non_empty(read_lines(raw)))) == {"a": 1, "b": 2}   # one item flows through at a time
```

### `yield from`

`yield from` delegates to another iterable:

```python
def flatten(nested):
    for item in nested:
        if isinstance(item, list):
            yield from flatten(item)
        else:
            yield item

assert list(flatten([1, [2, [3, 4]], 5])) == [1, 2, 3, 4, 5]
```

## `itertools`: the generator toolbox

```python
import itertools as it

assert list(it.islice(it.count(10), 3)) == [10, 11, 12]          # infinite counter, sliced
assert list(it.chain("ab", "cd")) == ["a", "b", "c", "d"]
assert list(it.batched("abcde", 2)) == [("a", "b"), ("c", "d"), ("e",)]   # 3.12+
assert list(it.pairwise([1, 2, 3])) == [(1, 2), (2, 3)]          # 3.10+
assert [k for k, _ in it.groupby("aabbbc")] == ["a", "b", "c"]
assert len(list(it.combinations(range(4), 2))) == 6
```

## Practice (original problems)

1. A generator that yields the squares up to N.
2. A generator that yields N random numbers between `low` and `high`.
3. Turn the string `"hello"` into an iterator with `iter()` and step through it.
4. Explain when to use a generator expression instead of a list comprehension.

<details><summary>Solutions</summary>

```python
import random

def gen_squares(n):
    for i in range(n):
        yield i ** 2

def rand_num(low, high, n):
    for _ in range(n):
        yield random.randint(low, high)

assert list(gen_squares(5)) == [0, 1, 4, 9, 16]
assert all(1 <= x <= 10 for x in rand_num(1, 10, 20))
s = iter("hello"); assert next(s) == "h"
```

4: when you only need to loop once (into `sum`, `any`, `max` or a `for` loop) and don't need random access or `len()`. It saves memory and can stop early.
</details>
