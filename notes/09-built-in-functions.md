# 09 · Useful Built-in Functions

> **Original notebooks:** [`09-Empty-Section-Skip/`](../09-Empty-Section-Skip/). Pierian Data labels this folder "skip" because it's no longer part of the video course, but the notebooks are still there, and these built-ins are worth knowing.
> [Index](README.md) · **Previous:** [08 · Milestone 2](08-milestone-2-blackjack.md) · **Next:** [10 · Decorators](10-decorators.md)

These built-ins all take **iterables**, and most return **lazy iterators**: values are produced on demand and can be consumed only once.

```mermaid
flowchart LR
    In["iterable<br/>[1, 2, 3, 4]"] --> M["map(f, ·)<br/>transform each"]
    In --> F["filter(pred, ·)<br/>keep some"]
    In --> Z["zip(·, other)<br/>pair up"]
    In --> E["enumerate(·)<br/>add index"]
    In --> R["reduce(f, ·)<br/>fold to one value"]
    In --> A["all / any<br/>→ bool"]
```

## Quick reference

| Function | Does | Example → result |
|---|---|---|
| `map(f, it, ...)` | apply `f` to each item (can take several iterables) | `map(pow, [2, 3], [2, 2])` → `4, 9` |
| `filter(pred, it)` | keep the items where `pred` is truthy | `filter(str.isdigit, "a1b2")` → `"1", "2"` |
| `zip(a, b, ...)` | pair items up; stops at the shortest | `zip("ab", [1, 2])` → `("a", 1), ("b", 2)` |
| `enumerate(it, start=0)` | yield `(index, item)` | `enumerate("ab")` → `(0, "a"), (1, "b")` |
| `functools.reduce(f, it, init)` | fold the items into one value | `reduce(operator.mul, [1, 2, 3, 4])` → `24` |
| `all(it)` / `any(it)` | are all / any items truthy? short-circuits | `all([])` → `True`! |
| `sum`, `min`, `max`, `sorted` | aggregate or order (accept `key=`) | `max(words, key=len)` |
| `complex(re, im)` | complex numbers | `complex(2, 3)` → `(2+3j)` |

```python
from functools import reduce
import operator

assert list(map(pow, [2, 3], [2, 2])) == [4, 9]
assert list(filter(str.isdigit, "a1b2")) == ["1", "2"]
assert dict(zip(["a", "b"], [1, 2])) == {"a": 1, "b": 2}       # build a dict from two lists
assert reduce(operator.mul, [1, 2, 3, 4]) == 24
assert all([]) is True and any([]) is False                    # empty-input edge cases
assert max(["kiwi", "banana", "fig"], key=len) == "banana"
assert complex(2, 3) == 2 + 3j
```

## Gotchas

```python
squares = map(lambda x: x * x, [1, 2, 3])
assert list(squares) == [1, 4, 9]
assert list(squares) == []          # ⚠️ already consumed: iterators are one-shot

assert list(zip([1, 2, 3], "ab")) == [(1, "a"), (2, "b")]   # silently drops the 3
try:
    list(zip([1, 2, 3], "ab", strict=True))                  # 3.10+: fail loudly instead
except ValueError:
    pass

rows = [("ada", 36), ("alan", 41)]
names, ages = zip(*rows)            # "unzip" with star-unpacking
assert names == ("ada", "alan")
```

> **Style note:** `reduce` was moved to `functools` in Python 3 because explicit loops, `sum`, `math.prod` or `max` are usually clearer. Use it only when there's no named built-in for the fold.

```python
import math
assert math.prod([1, 2, 3, 4]) == 24      # clearer than reduce(operator.mul, ...)
```

## Other built-ins worth knowing

```python
assert sorted({"b": 2, "a": 1}.items(), key=lambda kv: kv[1]) == [("a", 1), ("b", 2)]
assert list(reversed([1, 2, 3])) == [3, 2, 1]
assert divmod(17, 5) == (3, 2)                   # quotient and remainder in one call
assert abs(-4) == 4 and round(3.14159, 2) == 3.14
assert isinstance(True, int)                     # bool is a subclass of int!
assert sum([[1], [2, 3]], start=[]) == [1, 2, 3] # works, but itertools.chain is faster
```

## Practice (original problems)

1. Use `map` to get the length of every word in a sentence.
2. Use `reduce` to turn `[3, 4, 3, 2, 1]` into the integer `34321`.
3. Use `filter` to keep the words in a list that start with a given letter.
4. Use `zip` and a comprehension to join two lists of strings with a connector: `["a", "b"], ["x", "y"], "-"` → `["a-x", "b-y"]`.
5. Use `enumerate` to build a `{value: index}` dict.
6. Count how many items in a list match a predicate.

<details><summary>Solutions</summary>

```python
from functools import reduce

def word_lengths(phrase):    return list(map(len, phrase.split()))
def digits_to_num(digits):   return reduce(lambda acc, d: acc * 10 + d, digits)
def filter_words(words, ch): return list(filter(lambda w: w.startswith(ch), words))
def concatenate(a, b, sep):  return [f"{x}{sep}{y}" for x, y in zip(a, b)]
def d_list(items):           return {v: i for i, v in enumerate(items)}
def count_match(items, pred): return sum(map(pred, items))

assert word_lengths("How long are the words") == [3, 4, 3, 3, 5]
assert digits_to_num([3, 4, 3, 2, 1]) == 34321
assert filter_words(["hello", "are", "cat", "dog", "ham"], "h") == ["hello", "ham"]
assert concatenate(["A", "B"], ["a", "b"], "-") == ["A-a", "B-b"]
assert d_list(["a", "b", "c"]) == {"a": 0, "b": 1, "c": 2}
assert count_match([1, 2, 3, 4], lambda x: x > 2) == 2
```
</details>
