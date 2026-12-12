# 01 · Comparison and Logical Operators

> **Original notebooks:** [`01-Python Comparison Operators/`](../01-Python%20Comparison%20Operators/)
> [Index](README.md) · **Previous:** [00 · Objects](00-objects-and-data-structures.md) · **Next:** [02 · Statements](02-statements.md)

Comparisons return a `bool`. Logical operators combine those results.

| Operator | Meaning | Example → result |
|---|---|---|
| `==` | equal value | `2 == 2.0` → `True` |
| `!=` | not equal | `"a" != "A"` → `True` |
| `<` `<=` `>` `>=` | ordering | `"apple" < "banana"` → `True` (compares character by character) |
| `is` / `is not` | **same object** (identity) | `x is None` |
| `in` / `not in` | membership | `"py" in "python"` → `True` |
| `and` `or` `not` | logic | `True and not False` → `True` |

## `==` vs `is`

```mermaid
flowchart LR
    a["a = [1, 2]"] --> O1["list #1"]
    b["b = [1, 2]"] --> O2["list #2"]
    c["c = a"] --> O1
```

```python
a = [1, 2]
b = [1, 2]
c = a
assert a == b          # same value
assert a is not b      # but two different objects
assert a is c          # same object
```

> **Rule:** use `is` only for singletons: `None`, `True` and `False`. Write `if x is None:`, never `if x == None:`.

## Chained comparisons

Python reads `a < b < c` as `a < b and b < c`, and evaluates `b` only once.

```python
age = 30
assert 18 <= age < 65          # reads like maths
assert 1 < 2 > 1               # legal, but confusing: avoid it
```

## Short-circuit evaluation

`and` / `or` stop as soon as the answer is known, and they return **one of the operands**, not necessarily a `bool`.

```mermaid
flowchart LR
    A{"left side truthy?"} -->|"and: no"| R1["return left"]
    A -->|"and: yes"| R2["return right"]
    B{"left side truthy?"} -->|"or: yes"| R3["return left"]
    B -->|"or: no"| R4["return right"]
```

```python
items = []
assert (items and items[0]) == []       # safe: items[0] never runs
name = "" or "anonymous"                # a common default idiom...
assert name == "anonymous"
count = 0 or 10                         # ...but beware: 0 is falsy too!
assert count == 10                      # this may not be what you meant
```

Use `x if x is not None else default` when `0` or `""` are valid values.

## Self-check

1. What does `3 < 5 < 4` evaluate to?
2. Why is `x is None` preferred over `x == None`?
3. What does `[] or "empty"` return?

<details><summary>Answers</summary>

1. `False`, because it means `3 < 5 and 5 < 4`.
2. `is` can't be overridden by a class's `__eq__`, and it's faster. `None` is a singleton.
3. `"empty"`.
</details>
